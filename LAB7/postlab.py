scores={"Alice":85,"Bob":92,"Charlie":78,"Diana":95}
passed={k:v for k,v in scores.items() if v>=80}
print("Passed:",passed)
grades={k:("A" if v>=90 else "B" if v>=80 else "C") for k,v in scores.items()}
print("Grades:",grades)
ranked=dict(sorted(scores.items(),key=lambda x:x[1],reverse=True))
print("Ranked:",ranked)
