
from modules.pdf_extractor import extract_all_resumes
from modules.resume_matcher import match_resume, rank_candidates


print("\n===================================")
print("   AI RESUME MATCHING SYSTEM")
print("===================================")

# 1. Read complete Job Description
try:
    with open("job_description.txt", "r", encoding="utf-8") as file:
        job_description = file.read()

except FileNotFoundError:
    print("job_description.txt not found!")
    raise SystemExit

if not job_description.strip():
    print("Please enter a Job Description.")
    raise SystemExit


# 2. Extract all PDF resumes
print("\nReading candidate resumes...")

resumes = extract_all_resumes("uploads")

if not resumes:
    print("No readable PDF resumes found!")
    raise SystemExit


# 3. Compare each resume with complete JD
results = []

for filename, resume_text in resumes.items():

    print("\nAnalysing:", filename)

    match = match_resume(job_description, resume_text)

    results.append({
        "name": filename,
        "score": match["score"],
        "semantic": match["semantic_score"],
        "skill_score": match["skill_score"],
        "matched": match["matched"],
        "missing": match["missing"]
    })


# 4. Rank candidates
ranked = rank_candidates(results)


# 5. Display results
print("\n===================================")
print("       CANDIDATE RANKING")
print("===================================")

for rank, candidate in enumerate(ranked, 1):

    print(f"\nRank: {rank}")
    print("Resume:", candidate["name"])
    print("Overall Match:", candidate["score"], "%")
    print("Semantic Similarity:", candidate["semantic"], "%")
    print("Skill Match:", candidate["skill_score"], "%")
    print("Matched Skills:", candidate["matched"])
    print("Missing Skills:", candidate["missing"])


# 6. Best matching candidate
if ranked:

    best = ranked[0]

    print("\n===================================")
    print("       BEST MATCHING RESUME")
    print("===================================")

    print("Candidate:", best["name"])
    print("Overall Match:", best["score"], "%")
    print("Semantic Similarity:", best["semantic"], "%")
    print("Skill Match:", best["skill_score"], "%")
    print("Matched Skills:", best["matched"])

print("\nResume screening completed!")
