import json
import random

# Define course subjects and their distribution
subjects = {
    "Programming": 30,
    "Data Science": 25,
    "AI/ML": 20,
    "Web Development": 25,
    "Business": 15,
    "Design": 15,
    "Marketing": 10,
    "Mathematics": 10,
    "Science": 10,
    "Languages": 10,
    "Music": 10,
    "Photography": 10
}

# Define course difficulty levels with distribution
difficulties = {
    "Beginner": 40,
    "Intermediate": 35,
    "Advanced": 25
}

# Course name templates for each subject
course_templates = {
    "Programming": [
        "{} Fundamentals", "Advanced {}", "{} Masterclass", "{} for Beginners", 
        "Professional {}", "{} Bootcamp", "Complete {} Course", "Modern {} Development"
    ],
    "Data Science": [
        "{} Analytics", "{} for Data Science", "Big Data with {}", "{} Visualization",
        "Statistical {} Analysis", "Practical {} Applications", "{} in Data Engineering"
    ],
    "AI/ML": [
        "{} for Machine Learning", "AI with {}", "Deep Learning with {}", "{} Neural Networks",
        "{} for AI Applications", "Practical {} in AI", "Advanced {} Techniques in ML"
    ],
    "Web Development": [
        "{} for Web Development", "Modern {} Frameworks", "{} Frontend Mastery", 
        "{} Backend Development", "Full-Stack {}", "{} Web Applications", "Responsive {} Design"
    ],
    "Business": [
        "{} for Business", "Business {} Strategies", "{} Management", "Entrepreneurial {}",
        "Corporate {}", "{} Business Analysis", "Strategic {} Planning"
    ],
    "Design": [
        "{} Design Principles", "Creative {}", "Advanced {} Design", "{} for Designers",
        "Digital {} Design", "Modern {} Techniques", "UI/UX with {}"
    ],
    "Marketing": [
        "Digital {} Marketing", "{} Advertising", "Social Media {}", "Content {} Strategy",
        "{} Brand Management", "{} Marketing Analytics", "{} SEO Techniques"
    ],
    "Mathematics": [
        "Advanced {}", "{} Calculus", "Statistical {}", "Linear Algebra with {}",
        "Discrete {}", "Mathematical {} Modeling", "Applied {} Mathematics"
    ],
    "Science": [
        "{} Physics", "Advanced {} Chemistry", "Biological {}", "Environmental {} Science",
        "{} Engineering Principles", "Scientific {} Methods", "Experimental {} Techniques"
    ],
    "Languages": [
        "{} for Beginners", "Intermediate {}", "Advanced {} Conversation", "Business {}",
        "{} Grammar Mastery", "{} Pronunciation", "Cultural {} Immersion"
    ],
    "Music": [
        "{} Theory", "{} Composition", "{} Performance", "Digital {} Production",
        "{} Instrument Mastery", "Jazz {}", "Classical {} Techniques"
    ],
    "Photography": [
        "{} Photography", "Digital {} Techniques", "{} Lighting Mastery", "Portrait {}",
        "Landscape {}", "{} Editing", "Commercial {} Photography"
    ]
}

# Technology/topic names for each subject
topic_names = {
    "Programming": ["Python", "Java", "JavaScript", "C++", "C#", "Ruby", "Go", "Swift", "Kotlin", "Rust", "PHP"],
    "Data Science": ["Python", "R", "SQL", "Tableau", "Power BI", "Excel", "Hadoop", "Spark", "TensorFlow"],
    "AI/ML": ["Python", "TensorFlow", "PyTorch", "Keras", "Neural Networks", "Computer Vision", "NLP"],
    "Web Development": ["HTML/CSS", "JavaScript", "React", "Angular", "Vue", "Node.js", "Django", "Flask"],
    "Business": ["Finance", "Management", "Analytics", "Strategy", "Leadership", "Entrepreneurship"],
    "Design": ["Graphic", "UI/UX", "Web", "Product", "Interior", "Fashion", "Industrial"],
    "Marketing": ["Digital", "Social Media", "Content", "Email", "Inbound", "Growth"],
    "Mathematics": ["Calculus", "Algebra", "Statistics", "Probability", "Number Theory", "Differential Equations"],
    "Science": ["Physics", "Chemistry", "Biology", "Environmental", "Geology", "Astronomy"],
    "Languages": ["English", "Spanish", "French", "German", "Chinese", "Japanese", "Italian"],
    "Music": ["Piano", "Guitar", "Violin", "Voice", "Music Production", "Music Theory"],
    "Photography": ["Digital", "Portrait", "Landscape", "Street", "Wildlife", "Product"]
}

def generate_courses():
    courses = []
    course_id = 1
    
    for subject, count in subjects.items():
        for _ in range(count):
            template = random.choice(course_templates[subject])
            topic = random.choice(topic_names[subject])
            course_name = template.format(topic)
            
            difficulty = random.choices(
                list(difficulties.keys()), 
                weights=list(difficulties.values()),
                k=1
            )[0]
            
            if random.random() < 0.8:
                rating = round(random.uniform(3.8, 5.0), 1)
            else:
                rating = round(random.uniform(3.0, 4.0), 1)
                
            base_students = {
                "Beginner": random.randint(800, 5000),
                "Intermediate": random.randint(300, 2500),
                "Advanced": random.randint(100, 1500)
            }[difficulty]
            
            student_multiplier = 0.5 + (rating / 5) * 1.5
            students = int(base_students * student_multiplier)
            
            courses.append({
                "id": course_id,
                "name": course_name,
                "subject": subject,
                "difficulty": difficulty,
                "rating": rating,
                "students": students
            })
            
            course_id += 1
    
    return courses

def save_to_file(courses, filename="courses.json"):
    with open(filename, "w") as f:
        json.dump(courses, f, indent=2)

if __name__ == "__main__":
    courses = generate_courses()
    save_to_file(courses)
    print(f"Generated {len(courses)} courses and saved to courses.json")
