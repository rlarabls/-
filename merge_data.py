import ujson

files = [
    "consumer_cases_final.jsonl",
    "consumer_cases_backup.jsonl",
    "consumer_cases_resume.jsonl"
]

cases = []

# 데이터 통합
for file in files:
    with open(file, "r", encoding="utf-8-sig") as f:
        for line in f:
            cases.append(ujson.loads(line))

print("통합 전 사례 수:", len(cases))

# 중복 사례 제거
unique_cases = []

for case in cases:
    if case not in unique_cases:
        unique_cases.append(case)

print("중복 제거 후 사례 수:", len(unique_cases))
print("제거된 중복 사례 수:", len(cases) - len(unique_cases))

# 최종 데이터 저장
with open("consumer_cases_all.jsonl", "w", encoding="utf-8") as f:
    for case in unique_cases:
        f.write(ujson.dumps(case, ensure_ascii=False) + "\n")

print("최종 데이터 저장 완료")