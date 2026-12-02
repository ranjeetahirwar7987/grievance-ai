
def analyze_grievance(description):

    text = description.lower()

    # Category Detection
    if any(word in text for word in ["road", " सड़क", "pothole"]):
        category = "Road Problem"

    elif any(word in text for word in ["water", "पानी", "supply"]):
        category = "Water Problem"

    elif any(word in text for word in ["electricity", " बिजली", "light"]):
        category = "Electricity Problem"

    elif any(word in text for word in ["garbage", "कचरा", "cleaning"]):
        category = "Sanitation Problem"

    else:
        category = "General Complaint"

    # Priority Detection
    if any(word in text for word in ["urgent", "emergency", "accident", "danger"]):
        priority = "High"

    elif any(word in text for word in ["problem", "issue", "not working"]):
        priority = "Medium"

    else:
        priority = "Low"

    # Suggested Action
    if priority == "High":
        action = "Immediate Action Required"

    elif priority == "Medium":
        action = "Resolve Within 3 Days"

    else:
        action = "Review and Process"

    return {
        "category": category,
        "priority": priority,
        "suggested_action": action
    }


# Testing
if __name__ == "__main__":
    complaint = input("Enter your complaint: ")

    result = analyze_grievance(complaint)

    print("\n--- Grievance Analysis ---")
    print("Category:", result["category"])
    print("Priority:", result["priority"])
    print("Suggested Action:", result["suggested_action"])
