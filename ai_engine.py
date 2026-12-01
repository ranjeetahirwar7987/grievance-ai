from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import sqlite3


# 1. Similar Complaint Detection

def analyze_complaint(category, location, complaint):

    conn = sqlite3.connect("grievance.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, category, location, complaint FROM complaints"
    )

    records = cursor.fetchall()
    conn.close()

    similar = []

    for record in records:

        old_id, old_category, old_location, old_complaint = record

        if not old_complaint:
            continue

        vectorizer = TfidfVectorizer()

        try:
            vectors = vectorizer.fit_transform(
                [complaint, old_complaint]
            )

            score = cosine_similarity(
                vectors[0:1], vectors[1:2]
            )[0][0]

        except ValueError:
            score = 0

        if score >= 0.35:
            similar.append({
                "id": old_id,
                "category": old_category,
                "location": old_location,
                "similarity": round(score * 100, 2)
            })

    return similar


# 2. Root Cause Analysis

def find_root_cause(category, complaint):

    category = category.lower()
    complaint = complaint.lower()

    if category == "water":
        if "leak" in complaint or "pipeline" in complaint:
            return "Possible cause: Damaged water pipeline."
        return "Possible cause: Water supply problem."

    elif category == "electricity":
        return "Possible cause: Electricity supply problem."

    elif category == "road":
        return "Possible cause: Road maintenance problem."

    elif category == "education":
        return "Possible cause: Education service problem."

    return "Further investigation required."


# 3. Repeat Complaint Prevention

def get_repeat_patterns():

    conn = sqlite3.connect("grievance.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, location, COUNT(*)
        FROM complaints
        GROUP BY LOWER(category), LOWER(location)
        HAVING COUNT(*) >= 2
    """)

    results = cursor.fetchall()
    conn.close()

    return results


# 4. Complete Analysis

def complete_analysis(category, location, complaint):

    return {
        "similar_complaints": analyze_complaint(
            category, location, complaint
        ),
        "root_cause": find_root_cause(
            category, complaint
        )
    }