from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return 0

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        vectors = vectorizer.fit_transform([
            job_description,
            resume_text
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        return round(float(similarity) * 100, 2)

    except ValueError:
        return 0

def calculate_final_score(
    resume_text,
    job_description,
    resume_skills,
    job_skills
):

    text_score = calculate_similarity(
        resume_text,
        job_description
    )

    if job_skills:
        skill_score = (
            len(set(resume_skills) & set(job_skills))
            / len(set(job_skills))
        ) * 100
    else:
        skill_score = 0

    # 50% text similarity + 50% skill match.
    final_score = (
        0.50 * text_score
        + 0.50 * skill_score
    )

    return round(final_score, 2), round(text_score, 2), round(skill_score, 2)