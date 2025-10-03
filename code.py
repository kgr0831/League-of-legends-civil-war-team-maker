from itertools import combinations

class userInfo:
    def __init__(self, kName, kIndex, kLine, kTier):
        self._Name = kName
        self._Index = kIndex
        self._Line = kLine
        self._Tier = kTier

tierDict = {
    "아이언": 0, 
    "브론즈": 400,
    "실버": 800,
    "골드": 1200,
    "플레티넘": 1600,
    "에메랄드": 2000,
    "다이아몬드": 2400,
    "마스터": 2800,
    "그랜드마스터": 2800,
    "챌린저": 2800
}

tierGradeDict = {
    "4": 0,
    "3": 100,
    "2": 200,
    "1": 300
}

def GetPowerScore(tierName, tierGrade, tierPoint):
    if tierDict[tierName] >= 2800:  # 마스터 이상
        return tierDict[tierName] + int(tierPoint)
    return tierDict[tierName] + tierGradeDict[tierGrade] + int(tierPoint)

def GetAllPoint(players):
    return sum(user._Tier for user in players)

def LinePenalty(players):
    """
    라인이 겹치면 페널티 부여 (겹칠수록 큰 값)
    예: 라인 겹치지 않으면 0, 
        두 명이 같은 라인이면 +1, 세 명이면 더 커짐
    """
    lineCount = {}
    penalty = 0
    for u in players:
        lineCount[u._Line] = lineCount.get(u._Line, 0) + 1
    for count in lineCount.values():
        if count > 1:
            penalty += (count - 1)
    return penalty

# ====== 입력 ======
inputCount = int(input())
userList = []

for i in range(inputCount):
    name, line, tierName, tierGrade, tierPoint = map(str, input().split())
    tier = GetPowerScore(tierName, tierGrade, tierPoint)
    userList.append(userInfo(name, i, line, tier))

print("================================")

balancedTeams = list(combinations(userList, 5))
teamTuples = []

for i, team in enumerate(balancedTeams):
    opponent = set(userList) - set(team)
    diff = abs(GetAllPoint(team) - GetAllPoint(opponent))
    
    penalty = LinePenalty(team) + LinePenalty(opponent) # 1순위: 밸런스, 2순위: 라인
    teamTuples.append((diff, penalty, i))


teamTuples.sort(key=lambda x: (x[0], x[1], x[2]))
bestTeam = balancedTeams[teamTuples[0][2]]
opponentTeam = list(set(userList) - set(bestTeam))

print("=== 팀 A ===")
for u in bestTeam:
    print(u._Name, u._Line, end=" | ")

print("\n=== 팀 B ===")
for u in opponentTeam:
    print(u._Name, u._Line, end=" | ")
