"""
=====================================================================
 SEED.PY - first-time setup for the JP portfolio database
=====================================================================
 Run it from the project folder, next to app.py and db.py.
 It uses the SAME database connection as the website (from db import db),
 so there is nothing extra to configure.

 COMMANDS
 ---------------------------------------------------------------
   python seed.py                   create the admin login + database indexes
   python seed.py --sample          also add a few clearly-marked sample items
   python seed.py --remove-sample   delete ONLY the sample items again
   python seed.py --reset-password  change the password of an existing admin

 ADMIN EMAIL / PASSWORD
 ---------------------------------------------------------------
   Put ADMIN_EMAIL and ADMIN_PASSWORD in .env (or the environment) and
   remove them again after the first run, OR leave them out and the
   script will ask you. The password is stored hashed (never as text)
   and is never printed.

 IS IT SAFE TO RUN TWICE?  Yes.
   - an admin that already exists is skipped (unless --reset-password)
   - indexes that already exist are left as they are
   - sample items are added only once
   - nothing is ever dropped, and your real content is never touched

 SAMPLE ITEMS
 ---------------------------------------------------------------
   Every sample document has  "seed": true  and a "[Sample]" title,
   so --remove-sample can find exactly those and nothing else.
   They use online picture links (picsum.photos), so no files are
   written to static/uploads.
=====================================================================
"""

# ===== STARTS HERE: IMPORTS =====
import argparse
import getpass
import os
import re
import sys
from datetime import datetime, timezone

from werkzeug.security import generate_password_hash

try:                                   # lets ADMIN_EMAIL / ADMIN_PASSWORD come from .env
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from db import db                      # same connection the website uses
# ===== ENDS HERE: IMPORTS =====


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MIN_PASSWORD = 8


# =====================================================================
# ===== STARTS HERE: 1. INDEXES =====
#  Indexes make the common lookups fast as the site grows.
#  Only the unique email index changes behaviour (no two admins can
#  share an email); the rest are speed-ups.
# =====================================================================
def ensure_indexes():
    wanted = [
        (db.users,              "email",                               {"unique": True}),
        (db.works,              [("category", 1), ("createdAt", -1)],  {}),
        (db.works,              "youtubeId",                           {"sparse": True}),
        (db.testimonials,       [("createdAt", -1)],                   {}),
        (db["gallery"],         [("category", 1), ("createdAt", -1)],  {}),
        (db.enquiries,          [("type", 1), ("createdAt", -1)],      {}),
        (db.podcast_categories, "createdAt",                           {}),
    ]
    for collection, keys, options in wanted:
        try:
            collection.create_index(keys, **options)
        except Exception as exc:       # e.g. duplicate emails already in the database
            print(f"  ! index on {collection.name} skipped: {exc}")
    print("Indexes ready.")
# ===== ENDS HERE: 1. INDEXES =====


# =====================================================================
# ===== STARTS HERE: 2. ADMIN USER =====
# =====================================================================
def read_credentials():
    """Email + password from the environment, or ask in the terminal."""
    email = (os.environ.get("ADMIN_EMAIL") or "").strip().lower()
    if not email:
        email = input("Admin email: ").strip().lower()
    if not EMAIL_RE.match(email):
        sys.exit("That does not look like an email address.")

    password = os.environ.get("ADMIN_PASSWORD") or ""
    if not password:
        password = getpass.getpass("Admin password (hidden): ")
        if password != getpass.getpass("Repeat password: "):
            sys.exit("The two passwords do not match.")
    if len(password) < MIN_PASSWORD:
        sys.exit(f"Password must be at least {MIN_PASSWORD} characters.")
    return email, password


def create_admin(reset_password=False):
    email, password = read_credentials()
    existing = db.users.find_one({"email": email})
    hashed = generate_password_hash(password)
    now = datetime.now(timezone.utc)

    if existing and reset_password:
        db.users.update_one(
            {"_id": existing["_id"]},
            {"$set": {"passwordHash": hashed, "isActive": True,
                      "role": "admin", "updatedAt": now}},
        )
        print(f"Password updated for {email}.")
    elif existing:
        print(f"Admin {email} already exists - skipped (use --reset-password to change it).")
    else:
        db.users.insert_one({
            "email": email,
            "name": "Admin",
            "passwordHash": hashed,
            "role": "admin",
            "isActive": True,
            "createdAt": now,
            "updatedAt": now,
        })
        print(f"Admin {email} created. You can log in at /admin/login")
# ===== ENDS HERE: 2. ADMIN USER =====


# =====================================================================
# ===== STARTS HERE: 3. SAMPLE CONTENT =====
#  Same document shapes app.py writes. English is the main language for
#  works / books / gallery; Tamil is the main language for articles and
#  testimonials (see the language rules at the top of app.py).
# =====================================================================
SEED_COLLECTIONS = ["works", "testimonials", "gallery"]


def pic(name, w=800, h=1000):
    return f"https://picsum.photos/seed/{name}/{w}/{h}"


def with_pics(*names):
    images = [pic(n) for n in names]
    return {"images": images, "imagePath": images[0]}       # imagePath = first image


def add_sample(admin_id):
    if any(db[c].count_documents({"seed": True}) for c in SEED_COLLECTIONS):
        print("Sample content already added - skipped.")
        return

    now = datetime.now(timezone.utc)
    base = {"seed": True, "createdBy": admin_id, "createdAt": now, "updatedAt": now}

    # ----- starts here: works (one per category) -----
    works = [
        ("editor",        "[Sample] Short film edit",      "A sample editing credit. Replace it from the admin dashboard.", "[மாதிரி] குறும்பட படத்தொகுப்பு"),
        ("writer",        "[Sample] Magazine essay",       "A sample writing credit.",                                       "[மாதிரி] இதழ் கட்டுரை"),
        ("scriptwriter",  "[Sample] Screenplay",           "A sample screenplay credit.",                                    "[மாதிரி] திரைக்கதை"),
        ("guest_lecture", "[Sample] Guest lecture",        "A sample lecture or workshop.",                                  "[மாதிரி] சிறப்பு உரை"),
        ("judge",         "[Sample] Festival jury",        "A sample jury role.",                                            "[மாதிரி] திரைப்பட விழா நடுவர்"),
        ("shortfilms",    "[Sample] Documentary",          "A sample documentary credit.",                                   "[மாதிரி] ஆவணப்படம்"),
        ("poem",          "[Sample] Poem",                 "A sample poem entry.",                                           "[மாதிரி] கவிதை"),
    ]
    docs = [
        {**base, "category": cat, "name": name, "description": desc,
         **with_pics(f"work-{cat}-1", f"work-{cat}-2"),      # two images: shows the multi-image order
         "translations": {"ta": {"name": ta, "description": "மாதிரி விளக்கம்"}}}
        for cat, name, desc, ta in works
    ]
    # ----- ends here: works -----

    # ----- starts here: one book (also stored in `works`) -----
    docs.append({
        **base, "category": "books",
        "name": "[Sample] Book title", "author": "Sample Author",
        "tagline": "A one-line sample tagline.",
        "description": "First sample paragraph.\n\nSecond sample paragraph.",
        **with_pics("book-1", "book-2"),
        "translations": {"ta": {"name": "[மாதிரி] புத்தகம்", "author": "மாதிரி ஆசிரியர்",
                                "tagline": "மாதிரி வாசகம்", "description": "மாதிரி விளக்கம்."}},
    })
    # ----- ends here: book -----

    # ----- starts here: one article (Tamil main, English in translations.en) -----
    docs.append({
        **base, "category": "article", "articleType": "article",
        "name": "[மாதிரி] கட்டுரை தலைப்பு",
        "description": "இது ஒரு மாதிரி கட்டுரை சுருக்கம்.",
        "body": {"format": "plain_text", "text": "இது ஒரு மாதிரி கட்டுரை உள்ளடக்கம்."},
        "translations": {"en": {
            "title": "[Sample] Article title",
            "excerpt": "This is a sample article summary.",
            "bodyText": "This is sample article text.",
            "displayDate": now.strftime("%B %Y"),
        }},
        "categoryIds": [], "tags": [], "featured": False, "publishedAt": now,
        **with_pics("article-1"),
    })
    db.works.insert_many(docs)
    # ----- ends here: article -----

    # ----- starts here: testimonials (Tamil main, English in translations.en) -----
    db.testimonials.insert_many([
        {**base, "category": cat, "username": f"[மாதிரி] {ta}", "tagline": "மாதிரி",
         "review": "இது ஒரு மாதிரி கருத்து.",
         "images": [pic(f"person-{cat}", 200, 200)],
         "imagePath": pic(f"person-{cat}", 200, 200),
         "translations": {"en": {"username": f"[Sample] {en}", "tagline": "Sample",
                                 "review": "This is a sample review."}}}
        for cat, ta, en in [("students", "மாணவர்", "Student"),
                            ("film_industry", "திரைப்படத் துறை", "Film industry"),
                            ("literature", "இலக்கியம்", "Literature")]
    ])
    # ----- ends here: testimonials -----

    # ----- starts here: gallery -----
    db["gallery"].insert_many([
        {**base, "category": "digital", "name": "[Sample] Digital photo",
         **with_pics("gallery-digital-1", "gallery-digital-2"),
         "translations": {"ta": {"name": "[மாதிரி] டிஜிட்டல் புகைப்படம்"}}},
        {**base, "category": "events", "name": "[Sample] Event photo",
         "description": "A sample event description.",
         **with_pics("gallery-events-1"),
         "translations": {"ta": {"name": "[மாதிரி] நிகழ்வு", "description": "மாதிரி விளக்கம்."}}},
    ])
    # ----- ends here: gallery -----

    print("Sample content added (works, book, article, testimonials, gallery).")


def remove_sample():
    total = 0
    for name in SEED_COLLECTIONS:
        deleted = db[name].delete_many({"seed": True}).deleted_count
        total += deleted
    print(f"Removed {total} sample item(s). Your real content was not touched.")
# ===== ENDS HERE: 3. SAMPLE CONTENT =====


# =====================================================================
# ===== STARTS HERE: 4. RUN =====
# =====================================================================
def main(argv=None):
    parser = argparse.ArgumentParser(description="Set up the JP portfolio database.")
    parser.add_argument("--sample", action="store_true", help="also add marked sample content")
    parser.add_argument("--remove-sample", action="store_true", help="delete only the sample content")
    parser.add_argument("--reset-password", action="store_true", help="change an existing admin's password")
    args = parser.parse_args(argv)

    if args.remove_sample:                      # nothing else to do
        remove_sample()
        return

    ensure_indexes()
    create_admin(reset_password=args.reset_password)

    if args.sample:
        admin = db.users.find_one({"role": "admin"})
        add_sample(admin["_id"])


if __name__ == "__main__":
    main()
# ===== ENDS HERE: 4. RUN =====
