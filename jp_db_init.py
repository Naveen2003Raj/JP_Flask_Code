import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.errors import CollectionInvalid

load_dotenv()

MONGODB_URI = os.getenv(
    "MONGODB_URI", "mongodb://localhost:27017/"
)
DATABASE_NAME = os.getenv(
    "MONGODB_DATABASE", "jp_portfolio"
)

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
)

# Verify MongoDB connection
client.admin.command("ping")
db = client[DATABASE_NAME]

print(f"Connected to MongoDB: {DATABASE_NAME}")

# FINAL COLLECTIONS (6):
#   works, gallery, testimonials, enquiries, users, podcast_categories
# Books, articles and podcasts all live inside `works`
# as categories.

# Drop the old categories collection (replaced by works)
if "categories" in db.list_collection_names():
    db.drop_collection("categories")
    print("Dropped old collection: categories")

# Clean up old seeded sections and the old slug index in works
if "works" in db.list_collection_names():
    db["works"].delete_many({"category": {"$exists": False}})
    try:
        db["works"].drop_index("unique_work_slug")
        print("Dropped old index: unique_work_slug")
    except Exception:
        pass

# Rename contents -> articles so the migration below can find it
_names = db.list_collection_names()
if "contents" in _names and "articles" not in _names:
    db["contents"].rename("articles")
    print("Renamed collection: contents -> articles")

# Remove the old media_assets collection (no longer used).
# It is only dropped when it is empty, so no data is ever lost.
if "media_assets" in db.list_collection_names():
    if db["media_assets"].count_documents({}) == 0:
        db.drop_collection("media_assets")
        print("Dropped unused collection: media_assets")
    else:
        print("media_assets still has documents, so it was NOT dropped")


def create_collection(name, validator):
    """Create a collection with MongoDB schema validation."""
    if name not in db.list_collection_names():
        try:
            db.create_collection(
                name,
                validator={
                    "$jsonSchema": validator
                },
                validationLevel="strict",
                validationAction="error"
            )
            print(f"Created collection: {name}")
        except CollectionInvalid:
            pass
    else:
        # Apply/update validation on an existing collection
        db.command({
            "collMod": name,
            "validator": {"$jsonSchema": validator},
            "validationLevel": "strict",
            "validationAction": "error"
        })
        print(f"Updated validator: {name}")


# 1. ADMIN USERS COLLECTION
user_schema = {
    "bsonType": "object",
    "required": [
        "email", "passwordHash",
        "role", "isActive", "createdAt"
    ],
    "properties": {
        "email": {"bsonType": "string"},
        "passwordHash": {"bsonType": "string"},
        "role": {"enum": ["admin", "editor"]},
        "isActive": {"bsonType": "bool"},
        "createdAt": {"bsonType": "date"}
    }
}


# 2. WORKS COLLECTION
# Each document is one item under a category.
#
#   books    -> author + images[] (multiple images), no price
#   article  -> optional url + optional imagePath;
#               articleType is "article" or "newspaper"
#   podcast  -> name, description, youtubeUrl, youtubeId, duration,
#               podcastCategoryId; imagePath is the YouTube thumbnail
#   others   -> name, description, imagePath, optional url
WORK_CATEGORIES = [
    "editor", "writer", "scriptwriter",
    "guest_lecture", "judge", "shortfilms",
    "poem", "books", "article", "podcast"
]
_other_categories = [
    c for c in WORK_CATEGORIES
    if c not in ("books", "article")
]

works_schema = {
    "bsonType": "object",
    "required": [
        "category", "name", "description", "createdAt"
    ],
    "properties": {
        "category": {"enum": WORK_CATEGORIES},
        "name": {"bsonType": "string"},
        "description": {"bsonType": "string"},
        "tagline": {"bsonType": "string"},
        "author": {"bsonType": "string"},
        "imagePath": {"bsonType": ["string", "null"]},
        "images": {
            "bsonType": "array",
            "minItems": 1,
            "items": {"bsonType": "string"}
        },
        "url": {"bsonType": ["string", "null"]},
        "articleType": {"enum": ["article", "newspaper"]},
        "translations": {
            "bsonType": "object",
            "properties": {
                "ta": {
                    "bsonType": "object",
                    "properties": {
                        "name": {"bsonType": "string"},
                        "description": {"bsonType": "string"},
                        "tagline": {"bsonType": "string"},
                        "author": {"bsonType": "string"}
                    }
                }
            }
        },
        "youtubeUrl": {"bsonType": "string"},
        "youtubeId": {"bsonType": "string"},
        "duration": {"bsonType": "string"},
        "podcastCategoryId": {"bsonType": "objectId"},
        "createdBy": {"bsonType": "objectId"},
        "createdAt": {"bsonType": "date"},
        "updatedAt": {"bsonType": "date"}
    },
    # Per-category required fields
    "anyOf": [
        {
            "properties": {"category": {"enum": ["books"]}},
            "required": ["author", "images"]
        },
        {
            "properties": {"category": {"enum": ["article"]}}
        },
        {
            "properties": {"category": {"enum": _other_categories}},
            "required": ["imagePath"]
        }
    ]
}


# 3. TESTIMONIALS COLLECTION
testimonial_schema = {
    "bsonType": "object",
    "required": [
        "username", "imagePath", "review", "createdAt"
    ],
    "properties": {
        "username": {"bsonType": "string"},
        "imagePath": {"bsonType": "string"},
        "tagline": {"bsonType": "string"},
        "review": {"bsonType": "string"},
        "translations": {
            "bsonType": "object",
            "properties": {
                "en": {
                    "bsonType": "object",
                    "properties": {
                        "username": {"bsonType": "string"},
                        "tagline": {"bsonType": "string"},
                        "review": {"bsonType": "string"}
                    }
                }
            }
        },
        "createdAt": {"bsonType": "date"},
        "updatedAt": {"bsonType": "date"}
    }
}


# 4. ENQUIRIES COLLECTION
# type "book"    -> sent from a book page (bookId = _id of the
#                   books-category document in `works`)
# type "gallery" -> sent from a gallery image
# type "general" -> sent from anywhere else
enquiries_schema = {
    "bsonType": "object",
    "required": [
        "type", "firstName", "lastName",
        "phone", "message", "isRead", "createdAt"
    ],
    "properties": {
        "type": {"enum": ["book", "general", "gallery"]},
        "bookId": {"bsonType": "objectId"},
        "bookName": {"bsonType": "string"},
        "galleryId": {"bsonType": "objectId"},
        "imageName": {"bsonType": "string"},
        "firstName": {"bsonType": "string"},
        "lastName": {"bsonType": "string"},
        "phone": {"bsonType": "string"},
        "email": {"bsonType": "string"},
        "message": {"bsonType": "string"},
        "isRead": {"bsonType": "bool"},
        "createdAt": {"bsonType": "date"}
    }
}


# 5. GALLERY COLLECTION
_group_a = ["film_bw", "film_color", "digital"]
_group_b = [
    "published", "film_workshop",
    "award_ceremony", "events", "travel"
]

gallery_schema = {
    "bsonType": "object",
    "required": [
        "category", "imagePath",
        "imageSource", "createdAt"
    ],
    "properties": {
        "category": {"enum": _group_a + _group_b + ["personal"]},
        "imagePath": {"bsonType": "string"},
        "imageSource": {"enum": ["upload", "url"]},
        "name": {"bsonType": "string"},
        "description": {"bsonType": "string"},
        "translations": {
            "bsonType": "object",
            "properties": {
                "ta": {
                    "bsonType": "object",
                    "properties": {
                        "name": {"bsonType": "string"},
                        "description": {"bsonType": "string"}
                    }
                }
            }
        },
        "createdBy": {"bsonType": "objectId"},
        "createdAt": {"bsonType": "date"},
        "updatedAt": {"bsonType": "date"}
    },
    # Per-group required fields
    "anyOf": [
        {
            "properties": {"category": {"enum": _group_a}},
            "required": ["name"]
        },
        {
            "properties": {"category": {"enum": _group_b}},
            "required": ["name", "description"]
        },
        {
            "properties": {"category": {"enum": ["personal"]}}
        }
    ]
}

# 6. PODCAST CATEGORIES COLLECTION
# (not named "categories": this script drops that old collection)
podcast_category_schema = {
    "bsonType": "object",
    "required": ["name", "createdAt"],
    "properties": {
        "name": {"bsonType": "string"},
        "translations": {
            "bsonType": "object",
            "properties": {
                "ta": {
                    "bsonType": "object",
                    "properties": {"name": {"bsonType": "string"}}
                }
            }
        },
        "createdAt": {"bsonType": "date"},
        "updatedAt": {"bsonType": "date"}
    }
}

# Create collections and validators
create_collection("users", user_schema)
create_collection("works", works_schema)
create_collection("testimonials", testimonial_schema)
create_collection("enquiries", enquiries_schema)
create_collection("gallery", gallery_schema)
create_collection("podcast_categories", podcast_category_schema)


# MIGRATION: books / articles -> works
# Documents keep their original _id, so existing enquiries
# (bookId) still point at the right book. The script can be
# re-run safely. An old collection is only dropped after
# every document has been copied.
def migrate_into_works(source_name, transform):
    if source_name not in db.list_collection_names():
        return

    source = db[source_name]
    total = source.count_documents({})
    moved = 0
    now = datetime.now(timezone.utc)

    for doc in source.find():
        new_doc = transform(dict(doc), now)
        db["works"].replace_one(
            {"_id": new_doc["_id"]}, new_doc, upsert=True
        )
        moved += 1

    if moved == total:
        db.drop_collection(source_name)
        print(f"Migrated {moved} docs and dropped: {source_name}")
    else:
        print(f"{source_name}: only {moved}/{total} copied, NOT dropped")


def book_to_work(doc, now):
    doc.pop("price", None)
    doc["category"] = "books"
    doc.setdefault("createdAt", now)
    doc.setdefault("updatedAt", doc["createdAt"])
    return doc


def article_to_work(doc, now):
    # Old articles used `category` for article/newspaper
    doc["articleType"] = doc.pop("category", None) or "article"
    doc["category"] = "article"
    if not doc.get("name"):
        doc["name"] = doc.pop("title", "") or ""
    if not doc.get("description"):
        doc["description"] = doc.pop("excerpt", "") or ""
    for old_field in ("slug", "status", "type", "title", "excerpt"):
        doc.pop(old_field, None)
    doc.setdefault("createdAt", now)
    doc.setdefault("updatedAt", doc["createdAt"])
    return doc


migrate_into_works("books", book_to_work)
migrate_into_works("articles", article_to_work)

# Version history is no longer used. Only dropped when empty,
# so no data is ever lost.
if "content_versions" in db.list_collection_names():
    if db["content_versions"].count_documents({}) == 0:
        db.drop_collection("content_versions")
        print("Dropped unused collection: content_versions")
    else:
        print("content_versions still has documents, so it was NOT dropped")


# INDEXES

# Admin authentication
db["users"].create_index(
    [("email", ASCENDING)],
    unique=True,
    name="unique_user_email"
)

# Works listed by category, newest first
db["works"].create_index(
    [
        ("category", ASCENDING),
        ("createdAt", DESCENDING)
    ],
    name="works_by_category"
)

db["podcast_categories"].create_index(
    [("name", ASCENDING)],
    unique=True,
    name="unique_podcast_category_name"
)

db["testimonials"].create_index(
    [("createdAt", DESCENDING)],
    name="testimonials_newest_first"
)

# Enquiries, newest first
db["enquiries"].create_index(
    [("createdAt", DESCENDING)],
    name="enquiries_newest_first"
)

db["gallery"].create_index(
    [("category", ASCENDING), ("createdAt", DESCENDING)],
    name="gallery_by_category"
)

print("\nDatabase initialization completed.")
print("Collections:", db.list_collection_names())

client.close()