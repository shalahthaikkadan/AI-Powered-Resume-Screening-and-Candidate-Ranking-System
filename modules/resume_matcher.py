
from modules.nlp_processor import nlp, process_resume


def match_resume(job_description, resume_text):

    # Process complete job description
    job_doc = nlp(job_description)

    # Process complete resume
    resume_doc = nlp(resume_text)

    # Semantic similarity of complete documents
    similarity = job_doc.similarity(resume_doc)

    semantic_score = max(0, min(100, similarity * 100))

    # Extract skills from entire JD and resume
    job_data = process_resume(job_description)
    resume_data = process_resume(resume_text)

    job_skills = set(job_data["skills"])
    resume_skills = set(resume_data["skills"])

    matched = sorted(job_skills & resume_skills)
    missing = sorted(job_skills - resume_skills)

    # Calculate skill coverage
    if job_skills:
        skill_score = (
            len(matched) / len(job_skills)
        ) * 100

        # Combined score
        final_score = (
            0.70 * semantic_score
            + 0.30 * skill_score
        )
    else:
        final_score = semantic_score

    return {
        "score": round(final_score, 2),
        "semantic_score": round(semantic_score, 2),
        "skill_score": round(
            skill_score if job_skills else 0, 2
        ),
        "matched": matched,
        "missing": missing
    }


def rank_candidates(results):

    return sorted(
        results,
        key=lambda candidate: candidate["score"],
        reverse=True
    )
