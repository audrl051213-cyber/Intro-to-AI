
# ==========================================
# 이진 분류 성능평가 프로그램
# TP = True Positive
# FP = False Positive
# FN = False Negative
# TN = True Negative
# ==========================================

# 혼동행렬 값 사용자 입력
TP = int(input("TP 값을 입력하세요: "))
FP = int(input("FP 값을 입력하세요: "))
FN = int(input("FN 값을 입력하세요: "))
TN = int(input("TN 값을 입력하세요: "))

# 전체 데이터 수
N = TP + FP + FN + TN

# 0으로 나누는 오류 방지
def safe_div(a, b):
    return a / b if b != 0 else 0

# 1. 정확도 Accuracy
accuracy = safe_div(TP + TN, N)

# 2. 민감도 Sensitivity / Recall
sensitivity = safe_div(TP, TP + FN)

# 3. 특이도 Specificity
specificity = safe_div(TN, TN + FP)

# 4. 정밀도 Precision / PPV
precision = safe_div(TP, TP + FP)

# 5. 음성예측도 NPV
npv = safe_div(TN, TN + FN)

# 6. F1-score
f1_score = safe_div(
    2 * precision * sensitivity,
    precision + sensitivity
)

# 7. 오분류율 Error Rate
error_rate = safe_div(FP + FN, N)

# 혼동행렬 출력
print("========== 혼동행렬 ==========")
print("             실제 +    실제 -")
print(f"예측 +       {TP:5d}     {FP:5d}")
print(f"예측 -       {FN:5d}     {TN:5d}")

# 성능 평가 출력
print("\n========== 성능 평가 ==========")
print(f"정확도 Accuracy       : {accuracy:.2%}")
print(f"민감도 Sensitivity    : {sensitivity:.2%}")
print(f"특이도 Specificity    : {specificity:.2%}")
print(f"정밀도 Precision      : {precision:.2%}")
print(f"음성예측도 NPV         : {npv:.2%}")
print(f"F1-score              : {f1_score:.2%}")
print(f"오분류율 Error Rate    : {error_rate:.2%}")

# 오류 해석
print("\n========== 오류 해석 ==========")
print(f"FP(False Positive) = {FP}")
print(" -> 실제 음성을 양성으로 잘못 판단")
print(" -> 불필요한 검사나 처치 등 비용 발생 가능")

print()
print(f"FN(False Negative) = {FN}")
print(" -> 실제 양성을 음성으로 잘못 판단")
print(" -> 질병이나 이상을 놓치는 위험 발생 가능")
