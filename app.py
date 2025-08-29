import streamlit as st
import json
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --------------------------
# Setup
# --------------------------
BASE_DIR = os.path.dirname(__file__)
COURSES_FILE = os.path.join(BASE_DIR, "courses.json")

with open(COURSES_FILE, "r") as f:
    courses = json.load(f)

for course in courses:
    course['tags'] = f"{course['name']} {course['subject']} {course['difficulty']}"

st.set_page_config(page_title="E-Learning Recommendations", layout="wide", page_icon="📚")

# --------------------------
# Enhanced CSS (as per your screenshot)
# --------------------------
st.markdown("""
<style>
:root {
    --primary: #6366f1;
    --primary-dark: #4f46e5;
    --secondary: #10b981;
    --dark-bg: #0f172a;
    --card-bg: #1e293b;
    --text: #f1f5f9;
    --text-secondary: #94a3b8;
    --danger: #ef4444;
    --warning: #f59e0b;
    --success: #10b981;
}
body {
    background-color: var(--dark-bg);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: linear-gradient(135deg, var(--dark-bg) 0%, #1e293b 100%);
}
.card {
    border-radius: 16px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.12);
    padding: 20px;
    margin-bottom: 20px;
    background: var(--card-bg);
    transition: all 0.3s ease;
    border: 1px solid rgba(255,255,255,0.1);
    min-height: 220px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.difficulty-badge {
    padding: 4px 15px;
    border-radius: 20px;
    font-weight: 600;
    color: white;
    display: inline-block;
    font-size: 0.95rem;
}
.rating {
    display: flex;
    align-items: center;
    gap: 5px;
    margin: 8px 0;
}
.stars {
    color: #fbbf24;
    font-size: 1rem;
}
.enrolled-container {
    display: flex;
    gap: 24px;
    flex-wrap: wrap;
    margin-bottom: 24px;
}
.course-title {
    font-size: 1.2rem;
    font-weight: 700;
    margin-bottom: 12px;
    color: white;
    line-height: 1.4;
}
.course-meta {
    color: var(--text-secondary);
    font-size: 0.9rem;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 5px;
}
.stButton>button {
    padding: 8px 28px;
    border-radius: 10px;
    background: #222;
    color: #f6f6f6;
    font-weight: 600;
    border: 1px solid var(--primary);
    margin-top: 8px;
    transition: background .2s;
}
.stButton>button:hover {
    background: var(--primary);
    color: white;
}
</style>
""", unsafe_allow_html=True)

# --------------------------
# Header
# --------------------------
st.markdown("""
<div style="background: linear-gradient(90deg, #6366f1 0%, #4f46e5 100%);
    padding: 1.5rem; border-radius: 12px; margin-bottom: 2rem;
    box-shadow: 0 4px 20px rgba(0,0,0,0.2);">
    <h1 style="font-size: 2.5rem; font-weight: 800; margin-bottom: 0.5rem; color: white;">📚 Personalized E-Learning Recommendation System</h1>
    <p style="color: rgba(255,255,255,0.8); font-size: 1.1rem;">Discover courses tailored to your interests and skill level</p>
</div>
""", unsafe_allow_html=True)

# --------------------------
# Sidebar filters
# --------------------------
st.sidebar.markdown("""
<div style="margin-bottom: 20px;">
    <h2 style="color: white; margin-bottom: 12px;">🔍 Filters</h2>
    <p style="color: #94a3b8; font-size: 0.9rem;">Refine your course recommendations</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    subject_filter = st.multiselect(
        "📚 Select Subjects",
        options=sorted(set(c['subject'] for c in courses)),
        help="Filter by course subject area"
    )
    difficulty_filter = st.multiselect(
        "🎯 Select Difficulty Levels",
        options=sorted(set(c['difficulty'] for c in courses)),
        help="Filter by course difficulty"
    )
    min_rating = st.slider("⭐ Minimum Rating", 0.0, 5.0, 3.5, 0.1, help="Set minimum course rating")

filtered_courses = [
    c for c in courses
    if (not subject_filter or c['subject'] in subject_filter)
    and (not difficulty_filter or c['difficulty'] in difficulty_filter)
    and c['rating'] >= min_rating
]

st.sidebar.markdown(f"""
<div style="margin-top: 20px; padding: 15px; background: #1e293b; border-radius: 12px;">
    <h3 style="margin: 0; color: white;">Results</h3>
    <p style="margin: 5px 0 0 0; color: #94a3b8; font-size: 0.9rem;">{len(filtered_courses)} courses match your filters</p>
</div>
""", unsafe_allow_html=True)

# --------------------------
# Top Placement: Enrolled Courses Section
# --------------------------
st.markdown("""
<div style="margin: 30px 0 12px 0;">
    <h2 class="section-title">✅ Enrolled Courses</h2>
    <p style="color: #94a3b8;">Courses you're enrolled in appear here instantly</p>
</div>
""", unsafe_allow_html=True)

if "enrolled_courses" not in st.session_state:
    st.session_state.enrolled_courses = []

if st.session_state.enrolled_courses:
    st.markdown('<div class="enrolled-container">', unsafe_allow_html=True)
    for c in st.session_state.enrolled_courses:
        diff_color = '#10b981' if c['difficulty'] == 'Beginner' else '#f59e0b' if c['difficulty'] == 'Intermediate' else '#ef4444'
        stars = '★' * int(c['rating']) + '☆' * (5 - int(c['rating']))
        st.markdown(f'''
            <div class="card" style="min-width:300px;max-width:330px;">
                <h4 class="course-title">{c["name"]}</h4>
                <p class="course-meta">📚 {c["subject"]}</p>
                <p class="course-meta">
                    🎯 <span class="difficulty-badge" style="background:{diff_color};">{c["difficulty"]}</span>
                </p>
                <div class="rating">
                    <span class="stars">{stars}</span>
                    <span>({c["rating"]})</span>
                </div>
                <p class="course-meta">🎓 {c["students"]} students enrolled</p>
            </div>
        ''', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --------------------------
# Course Recommendations (optional)
# --------------------------
if filtered_courses:
    filtered_tags = [c['tags'] for c in filtered_courses]
    tfidf_matrix = TfidfVectorizer(stop_words='english').fit_transform(filtered_tags)
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    course_names = [c['name'] for c in filtered_courses]
    selected_course_name = st.selectbox(
        "Choose a course for recommendations:", 
        options=course_names,
        help="Find similar courses"
    )
    selected_index = next(i for i, c in enumerate(filtered_courses) if c['name'] == selected_course_name)
    similar_indices = cosine_sim[selected_index].argsort()[::-1][1:4]  # top 3

    st.markdown("""
    <div style="margin: 24px 0 12px 0;">
        <h2 class="section-title">🔥 Recommended For You</h2>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="enrolled-container">', unsafe_allow_html=True)
    for idx in similar_indices:
        c = filtered_courses[idx]
        diff_color = '#10b981' if c['difficulty'] == 'Beginner' else '#f59e0b' if c['difficulty'] == 'Intermediate' else '#ef4444'
        stars = '★' * int(c['rating']) + '☆' * (5 - int(c['rating']))
        st.markdown(f'''
            <div class="card" style="min-width:300px;max-width:330px;">
                <h4 class="course-title">{c["name"]}</h4>
                <p class="course-meta">📚 {c["subject"]}</p>
                <p class="course-meta">
                    🎯 <span class="difficulty-badge" style="background:{diff_color};">{c["difficulty"]}</span>
                </p>
                <div class="rating">
                    <span class="stars">{stars}</span>
                    <span>({c["rating"]})</span>
                </div>
                <p class="course-meta">🎓 {c["students"]} students enrolled</p>
            </div>
        ''', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --------------------------
# All Filtered Courses - Grid Layout
# --------------------------
st.markdown("""
<div style="margin: 30px 0 20px 0;">
    <h2 class="section-title">📝 All Available Courses</h2>
    <p style="color: #94a3b8;">Browse all courses matching your filters</p>
</div>
""", unsafe_allow_html=True)

for i in range(0, len(filtered_courses), 3):
    cols = st.columns(3)
    row_courses = filtered_courses[i:i+3]
    for j, course in enumerate(row_courses):
        with cols[j]:
            c = course
            diff_color = '#10b981' if c['difficulty'] == 'Beginner' else '#f59e0b' if c['difficulty'] == 'Intermediate' else '#ef4444'
            stars = '★' * int(c['rating']) + '☆' * (5 - int(c['rating']))
            st.markdown(f'''
                <div class="card">
                    <h4 class="course-title">{c["name"]}</h4>
                    <p class="course-meta">📚 {c["subject"]}</p>
                    <p class="course-meta">
                        🎯 <span class="difficulty-badge" style="background:{diff_color};">{c["difficulty"]}</span>
                    </p>
                    <div class="rating">
                        <span class="stars">{stars}</span>
                        <span>({c["rating"]})</span>
                    </div>
                    <p class="course-meta">🎓 {c["students"]} students enrolled</p>
                </div>
            ''', unsafe_allow_html=True)
            if st.button(f"✅ Enroll in {c['name']}", key=f"enroll_{i}_{j}"):
                if c not in st.session_state.enrolled_courses:
                    st.session_state.enrolled_courses.append(c)
