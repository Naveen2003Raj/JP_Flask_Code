"""
 FILE MAP
 ---------------------------------------------------------------
   1. CONFIG ............... app setup, constants, session settings
   2. IMAGE UPLOAD ......... validation, storage, multi-image helpers
   3. AUTH ................. login / logout / me
   4. GENERAL HELPERS ...... clean(), oid(), localize_*(), admin_required
   5. ADMIN: UPLOAD + STATS  /api/admin/upload, /api/admin/stats
   6. PAGES ................ HTML pages rendered with Jinja
   7. ARTICLES ............. /api/contents  (stored in `works`)
   8. WORKS ................ /api/works/<category>
   9. BOOKS ................ /api/books     (stored in `works`)
  10. TESTIMONIALS ......... /api/testimonials
  11. ENQUIRIES ............ /api/enquiries
  12. GALLERY .............. /api/gallery + /gallery-image/<id>
  13. PODCAST .............. /api/podcasts (episodes in `works`)
  14. RUN .................. python app.py (local development only)

 DATABASE COLLECTIONS
 ---------------------------------------------------------------
   users                -> admin logins
   works                -> works + books + articles + podcast episodes
                           (told apart by the `category` field)
   podcast_categories   -> podcast category names
   testimonials         -> reader / collaborator reviews
   gallery              -> photographs
   enquiries            -> contact + book enquiry messages

 LANGUAGE RULES  (important - easy to forget)
 ---------------------------------------------------------------
   works / books / podcast : main fields are ENGLISH, Tamil is in translations.ta
   articles                : main fields are TAMIL,   English is in translations.en
   testimonials            : main fields are TAMIL,   English is in translations.en
   gallery                 : main fields are ENGLISH, Tamil is in translations.ta
   ?lang=en|ta on public routes picks the language. If the translation
   is missing we fall back to the main field.

 
 HOW AN UPLOADED IMAGE IS STORED

   1. The admin picks a file in the dashboard. The browser sends it to
          POST /api/admin/upload          (multipart, field "images")
   2. store_image() checks it (type, size, real file bytes) and saves
      the FILE on this server's DISK, here:
          <project>/static/uploads/<folder>/<random-uuid>.<ext>
      <folder> is one of: works, testimonials, gallery, articles,
      books, misc.  The name is random, so two files never clash and
      nothing typed by the user ends up in the path.
   3. Only the URL of that file is saved in MongoDB, for example:
          "/static/uploads/works/3f9a1c...e2.jpg"
      The picture itself is NEVER stored inside MongoDB.
   4. Flask serves the file back through its normal /static route.
   5. The file is deleted from disk when the image is removed from an
      item, or when the item is deleted (delete_local_images).
   6. Production: static/uploads must be on a PERSISTENT disk and be
      included in backups. A deploy that replaces the project folder
      would delete every uploaded picture.
   7. Known gap: if an admin uploads a file but never saves the item,
      the file stays on disk (there is no "discard" endpoint yet).

 
 HOW AN IMAGE URL IS STORED
 
   1. Instead of uploading, the admin can paste a full link such as
          "https://example.com/photo.jpg"
   2. That link is saved EXACTLY as typed, in the same `images` list
      as uploaded pictures. Nothing is downloaded and no file is
      created in static/uploads.
   3. Visitors' browsers load it from the original website
      (gallery is different: the server fetches it, see section 12).
   4. Risks: the other website can delete, move or block the picture
      (hot-link protection). We never delete anything for these URLs
      because we do not own the file.
   5. Accepted prefixes: http://   https://   /static/
   6. Podcast episodes store the YouTube thumbnail URL automatically:
          https://img.youtube.com/vi/<videoId>/hqdefault.jpg

 TELL THEM APART IN CODE:  url.startswith(LOCAL_URL_PREFIX)
   True  -> uploaded file that lives on our disk (we may delete it)
   False -> external link (we never touch it)

 
 MULTI-IMAGE FEATURE  (read this before touching the admin UI)
 
 Every item with a picture (work, book, article, testimonial, gallery
 item) can hold MANY images in a fixed order.

 DATA SHAPE
   images     : ["/static/uploads/works/a.jpg", "https://...", ...]
                ORDER MATTERS - index 0 is the "cover" image.
   imagePath  : always equals images[0]. Kept only so older pages and
                old documents that read `imagePath` keep working.
                Never write imagePath by hand - use image_fields().

 HOW THE ADMIN UI SHOULD WORK  (frontend contract)
   1. Admin clicks "Add images" and picks one or more files.
   2. Browser sends them to POST /api/admin/upload as multipart
      (field name "images", repeated). Server replies:
          {"ok": true, "urls": ["/static/uploads/works/x.jpg", ...]}
   3. UI appends those urls to its local list and shows a PREVIEW
      STRIP in sequence (1, 2, 3 ...). A URL typed by hand can be
      added to the same list.
   4. Admin can click "Add images" again -> new images are appended
      after the existing ones, numbering continues (4, 5, ...).
   5. Admin can DRAG a preview to change its position. Only the
      local array is re-ordered (e.g. with SortableJS) - nothing is
      sent to the server until Save.
   6. A remove (x) button on each preview drops it from the array.
   7. On Save, the UI sends the final ordered array in the JSON body:
          {"name": "...", "images": ["a.jpg", "b.jpg", "c.jpg"]}
      The server stores exactly that order and sets imagePath to the
      first one. Public APIs return the array in the same order.

 SERVER RULES (enforced here, not in the browser)
   - at most MAX_IMAGES_PER_ITEM images per item
   - each file at most MAX_IMAGE bytes; jpg / jpeg / png / webp only
   - duplicate entries are removed, order of first appearance is kept
   - when an image is removed from an item (or the item is deleted),
     its uploaded file is deleted from disk too

 MOVING TO CLOUD STORAGE LATER
   Only store_image() and delete_local_images() know where files
   live. Change those two and everything else keeps working.

"""

# =====  IMPORTS =====
import os
import re
import uuid
from datetime import datetime, timezone
from functools import wraps
from urllib.parse import parse_qs, urlparse

import requests
from bson import ObjectId
from flask import (
    Blueprint, Flask, Response, abort, jsonify, redirect,
    render_template, request, send_from_directory, session,
)
from pymongo import ASCENDING, DESCENDING
from werkzeug.security import check_password_hash

from db import db          # the MongoDB database object (see db.py)

# ===== 1. CONFIG =====
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")        # signs the login cookie; keep it secret
app.json.ensure_ascii = False                        # keep Tamil text readable in JSON
app.config["TEMPLATES_AUTO_RELOAD"] = True           # edited .html templates show up without restarting

# Session cookie safety. Set SESSION_COOKIE_SECURE=1 in .env once the
# site runs on HTTPS (production), otherwise login will not stick.
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = os.environ.get("SESSION_COOKIE_SECURE") == "1"
# -----  Flask app + session settings -----


# -----  category lists and filters -----
# Generic work categories (use /api/works/<category>).
# Books and articles also live in the `works` collection, but have
# their own routes (/api/books and /api/contents) because their
# fields are different.
WORK_CATEGORIES = [
    "editor", "writer", "scriptwriter",
    "guest_lecture", "judge", "shortfilms", "poem", "podcast",
]

BOOK_FILTER = {"category": "books"}                  # Mongo filter: only books
ARTICLE_FILTER = {"category": "article"}             # Mongo filter: only articles
ARTICLE_CATEGORIES = ("article", "newspaper")        # stored in works as `articleType`

TESTIMONIAL_CATEGORIES = {"students", "film_industry", "literature"}

GALLERY_GROUP_A = {"film_bw", "film_color", "digital"}                 # image + name
GALLERY_GROUP_B = {"published", "film_workshop", "award_ceremony",     # image + name + description
                   "events", "travel"}
GALLERY_ALL = GALLERY_GROUP_A | GALLERY_GROUP_B | {"personal"}         # "personal" = image only

VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")        # a YouTube video id is always 11 characters


# =====  2. IMAGE UPLOAD =====

ALLOWED_EXT = {"jpg", "jpeg", "png", "webp"}
MAX_IMAGE = 3 * 1024 * 1024               # <-- CHANGE PER-FILE SIZE LIMIT HERE (3 MB)
MAX_IMAGES_PER_ITEM = 10                  # <-- CHANGE MAX IMAGES PER ITEM HERE

app.config["MAX_CONTENT_LENGTH"] = MAX_IMAGE * MAX_IMAGES_PER_ITEM + 1024 * 1024

# WHERE UPLOADED FILES LIVE ON DISK:
#   <project>/static/uploads/<folder>/<random-uuid>.<ext>
UPLOAD_ROOT = os.path.join(app.static_folder, "uploads")
UPLOAD_FOLDERS = {"works", "testimonials", "gallery", "articles", "books", "misc"}
IMAGE_REF_PREFIXES = ("http://", "https://", "/static/")   # the only accepted values
LOCAL_URL_PREFIX = "/static/uploads/"                      # marks files WE stored

# -----  error handler for oversized uploads -----
@app.errorhandler(413)
def too_large(_e):
    return jsonify({
        "error": (
            f"Upload too large. Each image must be {MAX_IMAGE // (1024 * 1024)}MB "
            f"or less, with at most {MAX_IMAGES_PER_ITEM} images at a time"
        )
    }), 413

# -----  image checks -----
def looks_like_image(head, ext):
    """Check the real file bytes (magic numbers), not just the extension."""
    if ext in ("jpg", "jpeg"):
        return head.startswith(b"\xff\xd8\xff")
    if ext == "png":
        return head.startswith(b"\x89PNG\r\n\x1a\n")
    if ext == "webp":
        return head[:4] == b"RIFF" and head[8:12] == b"WEBP"
    return False


def valid_image_ref(value):
    """An image reference must be a full URL or a path on our own server."""
    return isinstance(value, str) and value.startswith(IMAGE_REF_PREFIXES)

# -----  save one uploaded file to disk -----
def store_image(file, folder="misc"):
    """
    Validate and save ONE uploaded file.  Returns (url, error).

    STORAGE: the file is written to disk at
        static/uploads/<folder>/<random-uuid>.<ext>
    and the returned url ("/static/uploads/<folder>/<file>") is what
    gets saved in MongoDB.

    >>> THIS (with delete_local_images) IS WHAT TO CHANGE WHEN MOVING
    >>> TO CLOUD STORAGE.
    """
    if not file or not file.filename:
        return None, "No image selected"

    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED_EXT:
        return None, "Only jpg, jpeg, png or webp images are allowed"

    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)
    if size > MAX_IMAGE:
        return None, f"Each image must be {MAX_IMAGE // (1024 * 1024)}MB or less"

    head = file.read(12)
    file.seek(0)
    if not looks_like_image(head, ext):
        return None, "File is not a valid image"

    # ---- LOCAL STORAGE (current) ----
    target_dir = os.path.join(UPLOAD_ROOT, folder)
    os.makedirs(target_dir, exist_ok=True)
    filename = f"{uuid.uuid4().hex}.{ext}"          # random name: no clashes, no user input in path
    file.save(os.path.join(target_dir, filename))
    return f"{LOCAL_URL_PREFIX}{folder}/{filename}", None

    # ---- CLOUD (future): delete the local block above and use this ----
    # import cloudinary.uploader
    # res = cloudinary.uploader.upload(
    #     file, folder=f"jp_portfolio/{folder}", resource_type="image"
    # )
    # return res["secure_url"], None

# -----  delete uploaded files from disk -----
def delete_local_images(refs):
    """
    Delete uploaded files from disk. Only touches files that live inside
    UPLOAD_ROOT - external URLs and anything else are ignored, so a
    bad value in the database can never delete an unrelated file.

    Cloud storage: replace the body with the provider's delete call.
    """
    root = os.path.abspath(UPLOAD_ROOT)
    for ref in refs or []:
        if not isinstance(ref, str) or not ref.startswith(LOCAL_URL_PREFIX):
            continue                                # external link: not ours, never delete
        path = os.path.abspath(os.path.join(app.static_folder, ref[len("/static/"):]))
        if path.startswith(root + os.sep) and os.path.isfile(path):
            try:
                os.remove(path)
            except OSError:
                pass            # a leftover file is harmless; never fail the request for it

# -----  multi-image helpers -----
def get_images(doc):
    """Ordered image list of a document (works for old docs that only have imagePath)."""
    if doc.get("images"):
        return list(doc["images"])
    if doc.get("imagePath"):
        return [doc["imagePath"]]
    return []


def with_images(doc):
    """Make sure an outgoing document has BOTH `images` and `imagePath`."""
    images = get_images(doc)
    if images:
        doc["images"] = images
        doc["imagePath"] = images[0]
    return doc


def image_fields(images):
    """The two fields to $set / insert together. images[0] is the cover."""
    return {"images": images, "imagePath": images[0]}


def parse_images(raw, required=True):
    """
    Clean an image list sent by the browser. Returns (list, error).
    - trims, drops blanks and duplicates, keeps the order given
    - enforces MAX_IMAGES_PER_ITEM and valid_image_ref()
    """
    if raw is None:
        raw = []
    if not isinstance(raw, list):
        return None, "images must be a list"

    images, seen = [], set()
    for item in raw:
        if isinstance(item, str):
            item = item.strip()
            if item and item not in seen:
                seen.add(item)
                images.append(item)

    if required and not images:
        return None, "at least one image is required"
    if len(images) > MAX_IMAGES_PER_ITEM:
        return None, f"at most {MAX_IMAGES_PER_ITEM} images are allowed"
    if not all(valid_image_ref(i) for i in images):
        return None, "images must be http(s) URLs or uploaded images"
    return images, None


def read_images(data, required=True):
    """
    Read images from a JSON body. Accepts the new `images` list and,
    for older clients, a single `imagePath` string.
    """
    if "images" in data:
        raw = data["images"]
    elif "imagePath" in data:
        single = data["imagePath"]
        raw = [single] if isinstance(single, str) and single.strip() else []
    else:
        raw = []
    return parse_images(raw, required)


def apply_image_update(data, changes, removals, required):
    """
    Shared by every PUT route. If the request touches images, fill
    `changes` / `removals` for the Mongo update.
    Returns (error, new_images). new_images is None when the request
    did not touch images (so the caller must not clean up files).
    """
    if "images" not in data and "imagePath" not in data:
        return None, None
    images, err = read_images(data, required)
    if err:
        return err, None
    if images:
        changes.update(image_fields(images))
    else:                                   # only possible when required=False
        removals["images"] = ""
        removals["imagePath"] = ""
    return None, images


def remove_unused_images(old_doc, new_images):
    """After an update: delete files the item no longer uses."""
    if new_images is None:
        return
    delete_local_images([i for i in get_images(old_doc) if i not in new_images])

# =====  3. AUTH =====
#  POST /api/login   POST /api/logout   GET /api/me
@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    user = db.users.find_one({"email": email})
    if (
        not user
        or not user.get("isActive")
        or not check_password_hash(user["passwordHash"], password)
    ):
        # same message for every failure so attackers cannot guess which emails exist
        return jsonify({"error": "Invalid email or password"}), 401

    session.clear()
    session["user_id"] = str(user["_id"])
    session["role"] = user["role"]
    return jsonify({"ok": True, "email": user["email"], "role": user["role"]})

@app.route("/api/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"ok": True})

@app.route("/api/me")
def me():
    if "user_id" not in session:
        return jsonify({"loggedIn": False}), 401
    user = db.users.find_one(
        {"_id": ObjectId(session["user_id"])}, {"email": 1, "name": 1}
    ) or {}
    return jsonify({
        "loggedIn": True,
        "role": session.get("role"),
        "email": user.get("email", ""),
        "name": user.get("name", ""),
    })

# =====  4. GENERAL HELPERS =====
def clean(value):
    """Make Mongo data JSON-safe (ObjectId -> str), recursively."""
    if isinstance(value, ObjectId):
        return str(value)
    if isinstance(value, list):
        return [clean(v) for v in value]
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    return value

def oid(value):
    """Safe ObjectId(): returns None instead of raising on a bad id."""
    try:
        return ObjectId(value)
    except Exception:
        return None

def admin_required(fn):
    """Decorator: only a logged-in admin may call the route."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if session.get("role") != "admin":
            return jsonify({"error": "Login required"}), 401
        return fn(*args, **kwargs)
    return wrapper

def clean_text_fields(source, keys):
    """Return {key: stripped_text} for the keys that hold non-empty strings."""
    source = source or {}
    return {
        k: source[k].strip()
        for k in keys
        if isinstance(source.get(k), str) and source[k].strip()
    }

# -----  language helpers (one per collection shape) -----
def localize_testimonial(doc, lang):
    """Main fields Tamil; translations.en has English."""
    en = (doc.get("translations") or {}).get("en") or {}
    if lang == "en" and en.get("username"):
        doc["username"] = en["username"]
        doc["tagline"] = en.get("tagline") or doc.get("tagline", "")
        doc["review"] = en.get("review") or doc.get("review", "")
        doc["lang"] = "en"
    else:
        doc["lang"] = "ta"
    return with_images(doc)

def localize(doc, lang):
    """Articles: main fields Tamil; translations.en has English."""
    en = (doc.get("translations") or {}).get("en") or {}
    if lang == "en" and en.get("title"):
        doc["title"] = en["title"]
        doc["excerpt"] = en.get("excerpt") or doc.get("excerpt")
        doc["displayDate"] = en.get("displayDate") or doc.get("displayDate")
        if en.get("bodyText"):
            doc["body"] = {"format": "plain_text", "text": en["bodyText"]}
        doc["lang"] = "en"
    else:
        doc["lang"] = "ta"
    return doc

def localize_work(doc, lang):
    """Works: name/description are English; translations.ta holds Tamil."""
    ta = (doc.get("translations") or {}).get("ta") or {}
    if lang == "ta" and ta.get("name"):
        doc["name"] = ta["name"]
        doc["description"] = ta.get("description") or doc.get("description", "")
        doc["lang"] = "ta"
    else:
        doc["lang"] = "en"
    return with_images(doc)

BOOK_TA_FIELDS = ("name", "author", "tagline", "description")
def localize_book(doc, lang):
    """Books: fields are English; translations.ta holds Tamil."""
    ta = (doc.get("translations") or {}).get("ta") or {}
    if lang == "ta" and ta.get("name"):
        for k in BOOK_TA_FIELDS:
            if ta.get(k):
                doc[k] = ta[k]
        doc["lang"] = "ta"
    else:
        doc["lang"] = "en"
    return with_images(doc)

def article_out(doc):
    """
    Articles are stored in `works` (category "article"), with the Tamil
    title in `name` and the Tamil excerpt in `description`.
    This gives them back the shape the website expects:
    title, excerpt, slug, category (article / newspaper).
    The slug is simply the document _id.
    """
    doc["title"] = doc.get("name", "")
    doc["excerpt"] = doc.get("description", "")
    doc["slug"] = str(doc["_id"])
    doc["category"] = doc.get("articleType", "article")
    doc["type"] = "article"
    doc["status"] = "published"
    return with_images(doc)

# =====  5. ADMIN: IMAGE UPLOAD + DASHBOARD STATS =====
#  (must stay below admin_required)
#  POST /api/admin/upload     GET /api/admin/stats
# -----  upload one or many images -----
@app.route("/api/admin/upload", methods=["POST"])
@admin_required
def upload_image():
    """
    Upload ONE or MANY images in a single request.

      form field "images" (repeat it for each file)   <- preferred
      form field "image"  (single file, old clients)  <- still works
      form field "folder" one of UPLOAD_FOLDERS

    Replies: {"ok": true, "urls": [...], "url": urls[0]}
    `urls` keeps the same order the files were sent. All-or-nothing:
    if one file is invalid, files saved earlier in this request are
    deleted and nothing is kept.

    STORAGE: every file lands in static/uploads/<folder>/ on disk; the
    returned urls are what the admin form later saves in MongoDB.
    """
    folder = request.form.get("folder", "misc")
    if folder not in UPLOAD_FOLDERS:
        folder = "misc"

    files = request.files.getlist("images") or request.files.getlist("image")
    if not files:
        return jsonify({"error": "No image selected"}), 400
    if len(files) > MAX_IMAGES_PER_ITEM:
        return jsonify({"error": f"You can upload at most {MAX_IMAGES_PER_ITEM} images at a time"}), 400

    urls = []
    for f in files:
        url, err = store_image(f, folder)
        if err:
            delete_local_images(urls)       # roll back this batch
            return jsonify({"error": f"{f.filename or 'image'}: {err}"}), 400
        urls.append(url)

    return jsonify({"ok": True, "urls": urls, "url": urls[0]}), 201

# -----  dashboard numbers -----
@app.route("/api/admin/stats")
@admin_required
def admin_stats():
    by_cat = {c: 0 for c in WORK_CATEGORIES}
    for row in db.works.aggregate([{"$group": {"_id": "$category", "n": {"$sum": 1}}}]):
        if row["_id"] in by_cat:
            by_cat[row["_id"]] = row["n"]
    article_total = db.works.count_documents(ARTICLE_FILTER)
    return jsonify({
        "articles": {
            "total": article_total,
            "published": article_total,     # no draft state any more
        },
        "testimonials": db.testimonials.count_documents({}),
        "works": {"total": sum(by_cat.values()), "byCategory": by_cat},
        "books": db.works.count_documents(BOOK_FILTER),
        "gallery": db["gallery"].count_documents({}),
        "enquiries": {
            "total": db.enquiries.count_documents({}),
            "unread": db.enquiries.count_documents({"isRead": False}),
        },
    })
# ===== 6. PAGES  (HTML templates) =====
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/works")
def works():
    return render_template("works.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/podcast")
def podcast():
    return render_template("podcast.html")

@app.route("/video")
def video():
    return render_template("video.html")

@app.route("/article")
def article():
    return render_template("article.html")

@app.route("/book")
def book_page():
    return render_template("books.html")

# -----  admin pages -----
@app.route("/admin")
def admin():
    if session.get("role") == "admin":
        return redirect("/admin/dashboard")
    return redirect("/admin/login")

@app.route("/admin/login")
def admin_login():
    if session.get("role") == "admin":
        return redirect("/admin/dashboard")
    return render_template("admin/login.html")

@app.route("/admin/dashboard")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect("/admin/login")
    return render_template("admin/dashboard.html")

# -----  health check + fixed category list -----
@app.route("/api/health")
def health():
    db.command("ping")          # asks MongoDB "are you alive?"
    return jsonify({"status": "ok"})


@app.route("/api/categories")
def categories():
    """Fixed list of work categories (not stored in the database)."""
    return jsonify([
        {"slug": "editor", "name": "Editor"},
        {"slug": "writer", "name": "Writer"},
        {"slug": "scriptwriter", "name": "Scriptwriter"},
        {"slug": "guest_lecture", "name": "Guest Lecture"},
        {"slug": "judge", "name": "Judge"},
        {"slug": "shortfilms", "name": "Short Films"},
        {"slug": "poem", "name": "Poem"},
        {"slug": "podcast", "name": "Podcast"},
    ])

# =====  7. ARTICLES =====
#  Stored in `works` (category "article").
#  Tamil is the main language. Images are OPTIONAL for articles.
#  IMAGES: same `images` / `imagePath` fields as every other section.

def clean_en_article(data):
    return clean_text_fields(
        (data.get("translations") or {}).get("en"),
        ("title", "excerpt", "bodyText"),
    )

# -----  public article routes -----
@app.route("/api/contents")
def list_contents():
    lang = request.args.get("lang", "ta")
    limit = request.args.get("limit", type=int)
    query = dict(ARTICLE_FILTER)
    if request.args.get("category") in ARTICLE_CATEGORIES:
        query["articleType"] = request.args["category"]    # ?category=article | newspaper
    cursor = db.works.find(query, {"body": 0}).sort("publishedAt", -1)
    if limit:
        cursor = cursor.limit(limit)
    return jsonify(clean([localize(article_out(d), lang) for d in cursor]))

@app.route("/api/contents/<slug>")
def get_content(slug):
    _id = oid(slug)
    doc = db.works.find_one({"_id": _id, **ARTICLE_FILTER}) if _id else None
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    lang = request.args.get("lang", "ta")
    return jsonify(clean(localize(article_out(doc), lang)))
# -----  public article routes -----


# ----- admin article routes -----
@app.route("/api/admin/contents", methods=["GET"])
@admin_required
def admin_list_contents():
    docs = db.works.find(ARTICLE_FILTER, {"body": 0}).sort("updatedAt", -1)
    return jsonify(clean([article_out(d) for d in docs]))

@app.route("/api/admin/contents", methods=["POST"])
@admin_required
def create_content():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "Tamil title is required"}), 400

    category = data.get("category", "article")
    if category not in ARTICLE_CATEGORIES:
        return jsonify({"error": "category must be article or newspaper"}), 400

    url = (data.get("url") or "").strip()
    if url and not url.startswith(("http://", "https://")):
        return jsonify({"error": "link must start with http:// or https://"}), 400

    images, err = read_images(data, required=False)      # optional for articles
    if err:
        return jsonify({"error": err}), 400

    now = datetime.now(timezone.utc)
    en = clean_en_article(data)
    en["displayDate"] = now.strftime("%B %Y")            # date is automatic, e.g. "November 2026"

    doc = {
        "category": "article",                           # works category
        "articleType": category,                         # article | newspaper
        "name": title,                                   # Tamil title
        "description": (data.get("excerpt") or "").strip(),
        "body": {"format": "plain_text", "text": data.get("bodyText", "")},
        "translations": {"en": en},
        "categoryIds": [],
        "tags": data.get("tags", []),
        "featured": False,
        "createdBy": ObjectId(session["user_id"]),
        "createdAt": now,
        "updatedAt": now,
        "publishedAt": now,
    }
    if url:
        doc["url"] = url
    if images:
        doc.update(image_fields(images))

    result = db.works.insert_one(doc)
    new_id = str(result.inserted_id)
    return jsonify({"ok": True, "slug": new_id, "id": new_id}), 201

@app.route("/api/admin/contents/<slug>", methods=["PUT"])
@admin_required
def update_content(slug):
    data = request.get_json(silent=True) or {}
    _id = oid(slug)
    existing = db.works.find_one({"_id": _id, **ARTICLE_FILTER}) if _id else None
    if existing is None:
        return jsonify({"error": "Not found"}), 404

    changes, removals = {}, {}

    if "title" in data:
        title = (data["title"] or "").strip()
        if not title:
            return jsonify({"error": "Tamil title cannot be empty"}), 400
        changes["name"] = title

    if "excerpt" in data:
        changes["description"] = (data["excerpt"] or "").strip()

    if "bodyText" in data:
        changes["body"] = {"format": "plain_text", "text": data["bodyText"]}

    if "category" in data:
        if data["category"] not in ARTICLE_CATEGORIES:
            return jsonify({"error": "category must be article or newspaper"}), 400
        changes["articleType"] = data["category"]

    if "url" in data:                                    # empty value removes it
        value = (data["url"] or "").strip()
        if value and not value.startswith(("http://", "https://")):
            return jsonify({"error": "link must start with http:// or https://"}), 400
        if value:
            changes["url"] = value
        else:
            removals["url"] = ""

    # images optional: sending an empty list removes all images
    err, new_images = apply_image_update(data, changes, removals, required=False)
    if err:
        return jsonify({"error": err}), 400

    if "translations" in data:
        en = clean_en_article(data)
        old = (existing.get("translations") or {}).get("en") or {}
        if old.get("displayDate"):
            en["displayDate"] = old["displayDate"]       # keep the automatic date
        changes["translations"] = {"en": en}

    if not changes and not removals:
        return jsonify({"error": "Nothing to update"}), 400

    changes["updatedAt"] = datetime.now(timezone.utc)
    update = {"$set": changes}
    if removals:
        update["$unset"] = removals
    db.works.update_one({"_id": _id, **ARTICLE_FILTER}, update)
    remove_unused_images(existing, new_images)           # delete files no longer used
    return jsonify({"ok": True, "updated": slug})

@app.route("/api/admin/contents/<slug>", methods=["DELETE"])
@admin_required
def delete_content(slug):
    _id = oid(slug)
    if _id is None:
        return jsonify({"error": "Not found"}), 404
    doc = db.works.find_one_and_delete({"_id": _id, **ARTICLE_FILTER})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    delete_local_images(get_images(doc))                 # remove its uploaded files from disk
    return jsonify({"ok": True, "deleted": slug})
# -----  admin article routes -----

# =====  8. WORKS =====
#  Categories: editor, writer, scriptwriter, guest_lecture, judge,
#              shortfilms, poem, podcast
#  English is the main language; Tamil is translations.ta
#  IMAGES: required, at least one (images / imagePath)


def clean_ta(data):
    return clean_text_fields(
        (data.get("translations") or {}).get("ta"),
        ("name", "description"),
    )

# -----  public work routes -----
@app.route("/api/works/<category>")
def list_work_items(category):
    if category not in WORK_CATEGORIES:
        return jsonify({"error": "Unknown category"}), 404
    lang = request.args.get("lang", "ta")
    docs = db.works.find({"category": category}).sort("createdAt", -1)
    return jsonify(clean([localize_work(d, lang) for d in docs]))

@app.route("/api/works/<category>/<id>")
def get_work_item(category, id):
    _id = oid(id)
    if category not in WORK_CATEGORIES or _id is None:
        return jsonify({"error": "Invalid request"}), 400
    doc = db.works.find_one({"_id": _id, "category": category})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    lang = request.args.get("lang", "ta")
    return jsonify(clean(localize_work(doc, lang)))


# -----  admin work routes -----
@app.route("/api/admin/works/<category>", methods=["GET"])
@admin_required
def admin_list_work_items(category):
    if category not in WORK_CATEGORIES:
        return jsonify({"error": "Unknown category"}), 404
    docs = db.works.find({"category": category}).sort("createdAt", -1)
    return jsonify(clean([with_images(d) for d in docs]))   # both languages, for the edit form


@app.route("/api/admin/works/<category>", methods=["POST"])
@admin_required
def create_work_item(category):
    if category not in WORK_CATEGORIES:
        return jsonify({"error": "Unknown category"}), 404

    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    description = (data.get("description") or "").strip()
    if not name or not description:
        return jsonify({"error": "name and description are required"}), 400

    images, err = read_images(data, required=True)
    if err:
        return jsonify({"error": err}), 400

    now = datetime.now(timezone.utc)
    doc = {
        "category": category,
        "name": name,
        "description": description,
        **image_fields(images),
        "createdBy": ObjectId(session["user_id"]),
        "createdAt": now,
        "updatedAt": now,
    }

    url = (data.get("url") or "").strip()
    if url:
        doc["url"] = url

    ta = clean_ta(data)
    if ta:
        doc["translations"] = {"ta": ta}

    result = db.works.insert_one(doc)
    return jsonify({"ok": True, "id": str(result.inserted_id)}), 201


@app.route("/api/admin/works/<category>/<id>", methods=["PUT"])
@admin_required
def update_work_item(category, id):
    _id = oid(id)
    if category not in WORK_CATEGORIES or _id is None:
        return jsonify({"error": "Invalid request"}), 400

    existing = db.works.find_one({"_id": _id, "category": category})
    if existing is None:
        return jsonify({"error": "Not found"}), 404

    data = request.get_json(silent=True) or {}
    changes, removals = {}, {}

    for field in ("name", "description"):
        if field in data:
            value = (data[field] or "").strip()
            if not value:
                return jsonify({"error": f"{field} cannot be empty"}), 400
            changes[field] = value

    err, new_images = apply_image_update(data, changes, removals, required=True)
    if err:
        return jsonify({"error": err}), 400

    if "url" in data:                       # optional: empty value removes it
        value = (data["url"] or "").strip()
        if value:
            changes["url"] = value
        else:
            removals["url"] = ""

    if "translations" in data:
        ta = clean_ta(data)
        if ta:
            changes["translations"] = {"ta": ta}
        else:
            removals["translations"] = ""

    if not changes and not removals:
        return jsonify({"error": "Nothing to update"}), 400

    changes["updatedAt"] = datetime.now(timezone.utc)
    update = {"$set": changes}
    if removals:
        update["$unset"] = removals

    db.works.update_one({"_id": _id, "category": category}, update)
    remove_unused_images(existing, new_images)           # delete files no longer used
    return jsonify({"ok": True, "updated": id})

@app.route("/api/admin/works/<category>/<id>", methods=["DELETE"])
@admin_required
def delete_work_item(category, id):
    _id = oid(id)
    if category not in WORK_CATEGORIES or _id is None:
        return jsonify({"error": "Invalid request"}), 400
    doc = db.works.find_one_and_delete({"_id": _id, "category": category})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    delete_local_images(get_images(doc))                 # remove its uploaded files from disk
    return jsonify({"ok": True, "deleted": id})

# =====  9. BOOKS =====
#  Stored in `works` (category "books").
#  English is the main language; Tamil is translations.ta
#  IMAGES: required, at least one (images / imagePath)

def clean_book_ta(data):
    return clean_text_fields(
        (data.get("translations") or {}).get("ta"), BOOK_TA_FIELDS
    )

# -----  public book routes -----
@app.route("/api/books")
def list_books():
    lang = request.args.get("lang", "ta")
    docs = db.works.find(BOOK_FILTER).sort("createdAt", -1)
    return jsonify(clean([localize_book(d, lang) for d in docs]))


@app.route("/api/books/<id>")
def get_book(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400
    doc = db.works.find_one({"_id": _id, **BOOK_FILTER})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    lang = request.args.get("lang", "ta")
    return jsonify(clean(localize_book(doc, lang)))

# -----  admin book routes -----
@app.route("/api/admin/books", methods=["GET"])
@admin_required
def admin_list_books():
    docs = db.works.find(BOOK_FILTER).sort("createdAt", -1)
    return jsonify(clean([with_images(d) for d in docs]))   # both languages, for the edit form

@app.route("/api/admin/books", methods=["POST"])
@admin_required
def create_book():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    author = (data.get("author") or "").strip()
    description = (data.get("description") or "").strip()

    if not name or not author or not description:
        return jsonify({"error": "name, author and description are required"}), 400

    images, err = read_images(data, required=True)
    if err:
        return jsonify({"error": err}), 400

    now = datetime.now(timezone.utc)
    doc = {
        "category": "books",
        "name": name,
        "author": author,
        "description": description,
        **image_fields(images),
        "createdBy": ObjectId(session["user_id"]),
        "createdAt": now,
        "updatedAt": now,
    }

    tagline = (data.get("tagline") or "").strip()
    if tagline:
        doc["tagline"] = tagline

    ta = clean_book_ta(data)
    if ta:
        doc["translations"] = {"ta": ta}

    result = db.works.insert_one(doc)
    return jsonify({"ok": True, "id": str(result.inserted_id)}), 201

@app.route("/api/admin/books/<id>", methods=["PUT"])
@admin_required
def update_book(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400

    existing = db.works.find_one({"_id": _id, **BOOK_FILTER})
    if existing is None:
        return jsonify({"error": "Not found"}), 404

    data = request.get_json(silent=True) or {}
    changes, removals = {}, {}

    for field in ("name", "author", "description"):
        if field in data:
            value = (data[field] or "").strip()
            if not value:
                return jsonify({"error": f"{field} cannot be empty"}), 400
            changes[field] = value

    if "tagline" in data:                   # optional: empty value removes it
        value = (data["tagline"] or "").strip()
        if value:
            changes["tagline"] = value
        else:
            removals["tagline"] = ""

    err, new_images = apply_image_update(data, changes, removals, required=True)
    if err:
        return jsonify({"error": err}), 400

    if "translations" in data:
        ta = clean_book_ta(data)
        if ta:
            changes["translations"] = {"ta": ta}
        else:
            removals["translations"] = ""

    if not changes and not removals:
        return jsonify({"error": "Nothing to update"}), 400

    changes["updatedAt"] = datetime.now(timezone.utc)
    update = {"$set": changes}
    if removals:
        update["$unset"] = removals

    db.works.update_one({"_id": _id, **BOOK_FILTER}, update)
    remove_unused_images(existing, new_images)           # delete files no longer used
    return jsonify({"ok": True, "updated": id})


@app.route("/api/admin/books/<id>", methods=["DELETE"])
@admin_required
def delete_book(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400
    doc = db.works.find_one_and_delete({"_id": _id, **BOOK_FILTER})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    delete_local_images(get_images(doc))                 # remove its uploaded files from disk
    return jsonify({"ok": True, "deleted": id})

# =====  10. TESTIMONIALS =====
#  Tamil is the main language; English is translations.en
#  IMAGES: required, at least one (images / imagePath)

TESTIMONIAL_EN_FIELDS = ("username", "tagline", "review")

# -----  public testimonial routes -----
@app.route("/api/testimonials")
def list_testimonials():
    lang = request.args.get("lang", "ta")
    docs = db.testimonials.find().sort("createdAt", -1)
    return jsonify(clean([localize_testimonial(d, lang) for d in docs]))

@app.route("/api/testimonials/<id>")
def get_testimonial(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400
    doc = db.testimonials.find_one({"_id": _id})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    lang = request.args.get("lang", "ta")
    return jsonify(clean(localize_testimonial(doc, lang)))

# -----  admin testimonial routes -----
@app.route("/api/admin/testimonials", methods=["POST"])
@admin_required
def create_testimonial():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    review = (data.get("review") or "").strip()
    if not username or not review:
        return jsonify({"error": "username and review are required"}), 400

    images, err = read_images(data, required=True)
    if err:
        return jsonify({"error": err}), 400

    category = (data.get("category") or "").strip()
    if category not in TESTIMONIAL_CATEGORIES:
        return jsonify({"error": "Please choose a category"}), 400

    now = datetime.now(timezone.utc)
    doc = {
        "category": category,
        "username": username,
        **image_fields(images),
        "review": review,
        "createdBy": ObjectId(session["user_id"]),
        "createdAt": now,
        "updatedAt": now,
    }

    tagline = (data.get("tagline") or "").strip()
    if tagline:
        doc["tagline"] = tagline

    en = clean_text_fields((data.get("translations") or {}).get("en"), TESTIMONIAL_EN_FIELDS)
    if en:
        doc["translations"] = {"en": en}

    result = db.testimonials.insert_one(doc)
    return jsonify({"ok": True, "id": str(result.inserted_id)}), 201

@app.route("/api/admin/testimonials/<id>", methods=["PUT"])
@admin_required
def update_testimonial(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400

    existing = db.testimonials.find_one({"_id": _id})
    if existing is None:
        return jsonify({"error": "Not found"}), 404

    data = request.get_json(silent=True) or {}
    changes, removals = {}, {}

    for field in ("username", "review"):
        if field in data:
            value = (data[field] or "").strip()
            if not value:
                return jsonify({"error": f"{field} cannot be empty"}), 400
            changes[field] = value

    err, new_images = apply_image_update(data, changes, removals, required=True)
    if err:
        return jsonify({"error": err}), 400

    if "category" in data:
        value = (data["category"] or "").strip()
        if value not in TESTIMONIAL_CATEGORIES:
            return jsonify({"error": "Please choose a category"}), 400
        changes["category"] = value

    if "tagline" in data:                   # optional: empty value removes it
        value = (data["tagline"] or "").strip()
        if value:
            changes["tagline"] = value
        else:
            removals["tagline"] = ""

    if "translations" in data:
        en = clean_text_fields((data["translations"] or {}).get("en"), TESTIMONIAL_EN_FIELDS)
        if en:
            changes["translations"] = {"en": en}
        else:
            removals["translations"] = ""

    if not changes and not removals:
        return jsonify({"error": "Nothing to update"}), 400

    changes["updatedAt"] = datetime.now(timezone.utc)
    update = {"$set": changes}
    if removals:
        update["$unset"] = removals

    db.testimonials.update_one({"_id": _id}, update)
    remove_unused_images(existing, new_images)           # delete files no longer used
    return jsonify({"ok": True, "updated": id})


@app.route("/api/admin/testimonials/<id>", methods=["DELETE"])
@admin_required
def delete_testimonial(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400
    doc = db.testimonials.find_one_and_delete({"_id": _id})
    if doc is None:
        return jsonify({"error": "Not found"}), 404
    delete_local_images(get_images(doc))                 # remove its uploaded files from disk
    return jsonify({"ok": True, "deleted": id})

# =====  11. ENQUIRIES =====
#  "book" enquiries come from a book page (they carry bookId);
#  "general" enquiries come from the home-page contact modal.
#  No images in this section.

PHONE_RE = re.compile(r"^[0-9+\-\s()]{7,20}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# -----  public enquiry route -----
@app.route("/api/enquiries", methods=["POST"])
def create_enquiry():
    data = request.get_json(silent=True) or {}

    # honeypot: real visitors never fill this hidden field, bots do
    if (data.get("website") or "").strip():
        return jsonify({"ok": True}), 201

    first = (data.get("firstName") or "").strip()
    last = (data.get("lastName") or "").strip()
    phone = (data.get("phone") or "").strip()
    email = (data.get("email") or "").strip()
    message = (data.get("message") or "").strip()

    if not first or not last or not phone or not message:
        return jsonify({"error": "first name, last name, phone and message are required"}), 400
    if len(first) > 50 or len(last) > 50 or len(email) > 150 or len(message) > 1000:
        return jsonify({"error": "text is too long"}), 400
    if not PHONE_RE.match(phone) or len(re.sub(r"\D", "", phone)) < 7:
        return jsonify({"error": "enter a valid phone number"}), 400
    if email and not EMAIL_RE.match(email):
        return jsonify({"error": "enter a valid email"}), 400

    doc = {
        "type": "general",
        "firstName": first,
        "lastName": last,
        "phone": phone,
        "message": message,
        "isRead": False,
        "createdAt": datetime.now(timezone.utc),
    }
    if email:
        doc["email"] = email

    # from a book page: attach the book
    if data.get("bookId"):
        book_id = oid(data.get("bookId"))
        book = db.works.find_one({"_id": book_id, **BOOK_FILTER}) if book_id else None
        if book is None:
            return jsonify({"error": "Book not found"}), 404
        doc["type"] = "book"
        doc["bookId"] = book_id
        doc["bookName"] = book["name"]

    db.enquiries.insert_one(doc)
    return jsonify({"ok": True}), 201

# -----  admin enquiry routes -----
@app.route("/api/admin/enquiries", methods=["GET"])
@admin_required
def admin_list_enquiries():
    query = {}
    kind = request.args.get("type")
    if kind in ("book", "general"):
        query["type"] = kind
    docs = db.enquiries.find(query).sort("createdAt", -1)
    return jsonify(clean(list(docs)))


@app.route("/api/admin/enquiries/<id>", methods=["PUT"])
@admin_required
def update_enquiry(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400
    data = request.get_json(silent=True) or {}
    if "isRead" not in data:
        return jsonify({"error": "Nothing to update"}), 400
    result = db.enquiries.update_one(
        {"_id": _id}, {"$set": {"isRead": bool(data["isRead"])}}
    )
    if result.matched_count == 0:
        return jsonify({"error": "Not found"}), 404
    return jsonify({"ok": True, "updated": id})


@app.route("/api/admin/enquiries/<id>", methods=["DELETE"])
@admin_required
def delete_enquiry(id):
    _id = oid(id)
    if _id is None:
        return jsonify({"error": "Invalid id"}), 400
    result = db.enquiries.delete_one({"_id": _id})
    if result.deleted_count == 0:
        return jsonify({"error": "Not found"}), 404
    return jsonify({"ok": True, "deleted": id})

# =====  12. GALLERY =====
#  English is the main language; Tamil is translations.ta
#
#  Gallery uses JSON (not multipart) like every other section:
#    1. upload files first  -> POST /api/admin/upload (folder=gallery)
#    2. save the item       -> POST/PUT JSON with the ordered `images`
#
#  IMAGES: required, at least one. Stored in the `gallery` collection as
#    uploaded file -> "/static/uploads/gallery/<file>"  (file on our disk)
#    pasted link   -> "https://..."                      (external)
#
#  Public pages never see the real image URL. They get
#  /gallery-image/<id>?i=<index> and the server serves (uploaded file)
#  or fetches (pasted link) the picture, so the original website of a
#  pasted URL stays hidden.


# -----  validate a gallery payload -----
def build_gallery_doc(data, existing=None):
    """Validate a gallery payload. Returns (doc, error)."""
    category = (data.get("category") or "").strip()
    if category not in GALLERY_ALL:
        return None, "Invalid category"

    name = (data.get("name") or "").strip()
    desc = (data.get("description") or "").strip()
    if category in GALLERY_GROUP_A | GALLERY_GROUP_B and not name:
        return None, "Image name is required"
    if category in GALLERY_GROUP_B and not desc:
        return None, "Description is required"

    # Images: new list from the browser, or keep the existing ones on edit
    if existing is not None and "images" not in data and "imagePath" not in data:
        images = get_images(existing)
    else:
        images, err = read_images(data, required=True)
        if err:
            return None, err

        doc = {"category": category, **image_fields(images)}
    # required by the gallery schema; based on the cover image
    doc["imageSource"] = "url" if images[0].startswith(("http://", "https://")) else "upload"

    if category in GALLERY_GROUP_A | GALLERY_GROUP_B:
        doc["name"] = name
    if category in GALLERY_GROUP_B:
        doc["description"] = desc

    ta = clean_text_fields((data.get("translations") or {}).get("ta"), ("name", "description"))
    if ta and category != "personal":
        doc["translations"] = {"ta": ta}

    return doc, None

# -----  public gallery routes -----
@app.route("/api/gallery")
def list_gallery():
    query = {}
    if request.args.get("category"):
        query["category"] = request.args["category"]
    lang = request.args.get("lang", "en")

    items = []
    for d in db["gallery"].find(query).sort("createdAt", -1):
        ta = (d.get("translations") or {}).get("ta") or {}
        if lang == "ta":
            d["name"] = ta.get("name") or d.get("name")
            d["description"] = ta.get("description") or d.get("description")

        count = len(get_images(d))
        # proxied urls, in saved order; real urls are never exposed
        d["images"] = [f"/gallery-image/{d['_id']}?i={n}" for n in range(count)]
        d["image"] = d["images"][0] if d["images"] else ""      # cover (old pages use this)

        for k in ("imagePath", "imageSource", "translations", "createdBy"):
            d.pop(k, None)
        items.append(clean(d))
    return jsonify(items)


@app.route("/gallery-image/<id>")
def gallery_image(id):
    """Serve image number ?i=<index> (default 0) of a gallery item."""
    _id = oid(id)
    item = db["gallery"].find_one({"_id": _id}) if _id else None
    refs = get_images(item) if item else []
    index = request.args.get("i", 0, type=int)
    if not 0 <= index < len(refs):
        abort(404)
    ref = refs[index]

    if ref.startswith(LOCAL_URL_PREFIX):
        # our own file on disk: send_from_directory blocks path tricks like ../
        resp = send_from_directory(UPLOAD_ROOT, ref[len(LOCAL_URL_PREFIX):])
    else:
        # Photo added by URL: the server fetches it, so the original site stays hidden.
        # Only an admin can save these URLs. If this ever becomes public,
        # block private/internal addresses first (SSRF).
        try:
            r = requests.get(ref, timeout=8, stream=True,headers={"User-Agent": "Mozilla/5.0 (JP portfolio gallery)"})
            ctype = r.headers.get("Content-Type", "")
            if r.status_code != 200 or not ctype.startswith("image/"):
                app.logger.warning("Gallery image failed: %s status=%s type=%s",ref, r.status_code, ctype)
                abort(404)
            data = r.raw.read(6 * 1024 * 1024 + 1, decode_content=True)
            if len(data) > 6 * 1024 * 1024:
                abort(404)
        except requests.RequestException:
            abort(404)
        resp = Response(data, mimetype=ctype)

    resp.headers["Cache-Control"] = "public, max-age=86400"
    return resp

# -----  admin gallery routes -----
@app.route("/api/admin/gallery")
@admin_required
def admin_list_gallery():
    items = [clean(with_images(d)) for d in db["gallery"].find().sort("createdAt", -1)]
    return jsonify(items)


@app.route("/api/admin/gallery", methods=["POST"])
@admin_required
def create_gallery():
    data = request.get_json(silent=True) or {}
    doc, err = build_gallery_doc(data)
    if err:
        return jsonify({"error": err}), 400
    now = datetime.now(timezone.utc)
    doc["createdAt"] = doc["updatedAt"] = now
   

    res = db["gallery"].insert_one(doc)
    return jsonify({"message": "Saved successfully", "id": str(res.inserted_id)}), 201


@app.route("/api/admin/gallery/<id>", methods=["PUT"])
@admin_required
def update_gallery(id):
    _id = oid(id)
    existing = db["gallery"].find_one({"_id": _id}) if _id else None
    if not existing:
        return jsonify({"error": "Not found"}), 404

    data = request.get_json(silent=True) or {}
    doc, err = build_gallery_doc(data, existing)
    if err:
        return jsonify({"error": err}), 400

    doc["createdAt"] = existing["createdAt"]
    doc["updatedAt"] = datetime.now(timezone.utc)
    db["gallery"].replace_one({"_id": existing["_id"]}, doc)
    remove_unused_images(existing, doc["images"])      # old uploaded files no longer used
    return jsonify({"message": "Updated successfully"})


@app.route("/api/admin/gallery/<id>", methods=["DELETE"])
@admin_required
def delete_gallery(id):
    _id = oid(id)
    existing = db["gallery"].find_one_and_delete({"_id": _id}) if _id else None
    if not existing:
        return jsonify({"error": "Not found"}), 404
    delete_local_images(get_images(existing))          # remove its uploaded files from disk
    return jsonify({"message": "Deleted successfully"})

# =====  13. PODCAST =====
#  Episodes live in `works` (category "podcast"); category names live in
#  the `podcast_categories` collection.
#
#  IMAGES: podcasts do NOT use uploads or the `images` list. Each episode
#  stores only `imagePath`, set automatically to the YouTube thumbnail
#  URL  https://img.youtube.com/vi/<videoId>/hqdefault.jpg  (an external
#  link, so nothing is saved on our disk).
#
#  All routes are created inside register_podcast_routes(), which is
#  called once near the end of this section. Without that call none of
#  these routes exist.


# -----  podcast helper functions -----
def youtube_id(url):
    """Return the video id from any common YouTube link, else None."""
    url = (url or "").strip()
    if "://" not in url:
        url = "https://" + url
    try:
        u = urlparse(url)
    except ValueError:
        return None
    host = (u.hostname or "").lower()
    for prefix in ("www.", "m.", "music."):
        if host.startswith(prefix):
            host = host[len(prefix):]
    parts = [p for p in u.path.split("/") if p]
    vid = None
    if host == "youtu.be" and parts:
        vid = parts[0]
    elif host in ("youtube.com", "youtube-nocookie.com"):
        if parts[:1] == ["watch"]:
            vid = parse_qs(u.query).get("v", [None])[0]
        elif len(parts) >= 2 and parts[0] in ("embed", "shorts", "live", "v"):
            vid = parts[1]
    return vid if vid and VIDEO_ID.match(vid) else None

def _text(data, key):
    value = data.get(key) if isinstance(data, dict) else None
    return value.strip() if isinstance(value, str) else ""

def _oid(value):
    return ObjectId(value) if ObjectId.is_valid(str(value)) else None

def _error(message, status=400):
    return jsonify({"error": message}), status


def _body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}

def _tamil(data):
    ta = (data.get("translations") or {}) if isinstance(data.get("translations"), dict) else {}
    return ta.get("ta") if isinstance(ta.get("ta"), dict) else {}

def category_json(c, count=0):
    return {
        "_id": str(c["_id"]),
        "name": c["name"],
        "translations": c.get("translations", {}),
        "count": count,
    }

def episode_json(d):
    created = d.get("createdAt")
    return {
        "_id": str(d["_id"]),
        "name": d.get("name", ""),
        "description": d.get("description", ""),
        "translations": d.get("translations", {}),
        "youtubeUrl": d.get("youtubeUrl") or d.get("url") or "",
        "youtubeId": d.get("youtubeId", ""),
        "podcastCategoryId": str(d.get("podcastCategoryId") or ""),
        "duration": d.get("duration", ""),
        "imagePath": d.get("imagePath") or "",
        "createdAt": created.isoformat() if created else None,
    }
# -----  podcast helper functions -----

# -----  register_podcast_routes (all podcast routes) -----
def register_podcast_routes(app, db, admin_required):
    bp = Blueprint("podcast_api", __name__)
    works = db["works"]
    categories = db["podcast_categories"]

    def category_list():
        counts = {}
        for d in works.find({"category": "podcast", "youtubeId": {"$exists": True}},
                            {"podcastCategoryId": 1}):
            key = d.get("podcastCategoryId")
            counts[key] = counts.get(key, 0) + 1
        return [category_json(c, counts.get(c["_id"], 0))
                for c in categories.find().sort("createdAt", ASCENDING)]

    # -----  public podcast routes -----
    @bp.get("/api/podcasts")
    def public_list():
        episodes = works.find(
            {"category": "podcast", "youtubeId": {"$exists": True}}
        ).sort("createdAt", ASCENDING)
        return jsonify({
            "categories": category_list(),
            "episodes": [episode_json(d) for d in episodes],
        })

    @bp.get("/api/podcasts/video/<video_id>")
    def public_video(video_id):
        d = works.find_one({"category": "podcast", "youtubeId": video_id})
        if not d:
            return _error("Not found", 404)
        return jsonify(episode_json(d))
    # -----  public podcast routes -----

    # -----  admin podcast category routes -----
    def read_category(data, current_id=None):
        name = _text(data, "name")
        if not name:
            return None, _error("Category name (English) is required")
        if any(c["name"].lower() == name.lower() and c["_id"] != current_id
               for c in categories.find({}, {"name": 1})):
            return None, _error("That category already exists", 409)
        return {"name": name,
                "translations": {"ta": {"name": _text(_tamil(data), "name")}}}, None

    @bp.get("/api/admin/podcast-categories")
    @admin_required
    def list_categories():
        return jsonify(category_list())

    @bp.post("/api/admin/podcast-categories")
    @admin_required
    def create_category():
        doc, err = read_category(_body())
        if err:
            return err
        doc["createdAt"] = doc["updatedAt"] = datetime.now(timezone.utc)
        doc["_id"] = categories.insert_one(doc).inserted_id
        return jsonify(category_json(doc)), 201

    @bp.put("/api/admin/podcast-categories/<cid>")
    @admin_required
    def update_category(cid):
        oid = _oid(cid)
        if not oid or not categories.find_one({"_id": oid}):
            return _error("Category not found", 404)
        doc, err = read_category(_body(), oid)
        if err:
            return err
        doc["updatedAt"] = datetime.now(timezone.utc)
        categories.update_one({"_id": oid}, {"$set": doc})
        return jsonify(category_json(categories.find_one({"_id": oid})))

    @bp.delete("/api/admin/podcast-categories/<cid>")
    @admin_required
    def delete_category(cid):
        oid = _oid(cid)
        if not oid or not categories.find_one({"_id": oid}):
            return _error("Category not found", 404)
        used = works.count_documents({"category": "podcast", "podcastCategoryId": oid})
        if used:
            return _error(f"{used} episode(s) use this category. Move or delete them first.", 409)
        categories.delete_one({"_id": oid})
        return jsonify({"ok": True})

    # -----  admin podcast episode routes -----
    def read_episode(data, current_id=None):
        name, description = _text(data, "name"), _text(data, "description")
        url = _text(data, "youtubeUrl")
        vid = youtube_id(url)
        cat = _oid(data.get("podcastCategoryId"))
        if not vid:
            return None, _error("Enter a valid YouTube video link")
        if not cat or not categories.find_one({"_id": cat}):
            return None, _error("Choose a category")
        if not name or not description:
            return None, _error("English title and description are required")
        other = works.find_one({"category": "podcast", "youtubeId": vid})
        if other and other["_id"] != current_id:
            return None, _error("This video is already added", 409)
        ta = _tamil(data)
        link = f"https://www.youtube.com/watch?v={vid}"
        return {
            "category": "podcast",
            "name": name,
            "description": description,
            "translations": {"ta": {"name": _text(ta, "name"),
                                    "description": _text(ta, "description")}},
            "youtubeUrl": link,
            "youtubeId": vid,
            "url": link,
            # IMAGE URL: the YouTube thumbnail (external link, not uploaded to our disk)
            "imagePath": f"https://img.youtube.com/vi/{vid}/hqdefault.jpg",
            "podcastCategoryId": cat,
            "duration": _text(data, "duration"),
        }, None

    @bp.get("/api/admin/podcasts")
    @admin_required
    def admin_list():
        docs = works.find({"category": "podcast"}).sort("createdAt", DESCENDING)
        return jsonify([episode_json(d) for d in docs])

    @bp.post("/api/admin/podcasts")
    @admin_required
    def create_episode():
        doc, err = read_episode(_body())
        if err:
            return err
        doc["createdAt"] = doc["updatedAt"] = datetime.now(timezone.utc)
        doc["_id"] = works.insert_one(doc).inserted_id
        return jsonify(episode_json(doc)), 201

    @bp.put("/api/admin/podcasts/<eid>")
    @admin_required
    def update_episode(eid):
        oid = _oid(eid)
        if not oid or not works.find_one({"_id": oid, "category": "podcast"}):
            return _error("Episode not found", 404)
        doc, err = read_episode(_body(), oid)
        if err:
            return err
        doc["updatedAt"] = datetime.now(timezone.utc)
        works.update_one({"_id": oid}, {"$set": doc})
        return jsonify(episode_json(works.find_one({"_id": oid})))

    @bp.delete("/api/admin/podcasts/<eid>")
    @admin_required
    def delete_episode(eid):
        oid = _oid(eid)
        if not oid or not works.delete_one({"_id": oid, "category": "podcast"}).deleted_count:
            return _error("Episode not found", 404)
        return jsonify({"ok": True})
    # -----  admin podcast episode routes -----

    app.register_blueprint(bp)
# -----  register_podcast_routes -----


# -----  connect the podcast routes -----
# Without this line none of the podcast routes exist.
register_podcast_routes(app, db, admin_required)
# -----  connect the podcast routes -----

# =====  14. RUN =====

# `python app.py` is for your own PC only: debug + auto-reload are ON by
# default so code and template edits show up immediately.
# In production the site runs with a real server (gunicorn app:app),
# which never runs this block, so debug is never on there.
# Set FLASK_DEBUG=0 in .env if you want debug off locally too.
if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG", "1") == "1")
