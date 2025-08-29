# Placeholder for collaborative filtering / neural CF functions
import numpy as np

def dummy_collaborative_filtering(user_course_matrix, top_n=5):
    """
    Example: returns top_n course indices based on dummy collaborative filtering
    """
    course_scores = np.random.rand(user_course_matrix.shape[1])
    top_indices = course_scores.argsort()[::-1][:top_n]
    return top_indices
