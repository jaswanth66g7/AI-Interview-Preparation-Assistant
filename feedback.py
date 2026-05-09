def generate_feedback(score):

    if score >= 85:
        return """
        Excellent performance!
        Your answer is confident, detailed, and technically strong.
        """

    elif score >= 70:
        return """
        Good answer.
        Try adding more project-related examples and technical depth.
        """

    elif score >= 50:
        return """
        Average performance.
        Improve confidence and explain your ideas more clearly.
        """

    else:
        return """
        Needs improvement.
        Practice communication and include more relevant technical keywords.
        """