import streamlit as st

st.title("🛒 미니 장바구니")

# 1. 데이터 정의
items = ["연필", "지우개", "붓", "물감"]
prices = [5000, 1000, 10000, 30000]

# 2. 입력 받기 (잔액 및 물건 선택)
r = st.number_input("잔액을 입력하세요:", min_value=0, value=50000)

# 여러 개를 동시에 선택할 수 있는 멀티셀렉트 위젯 사용 (기존의 장바구니 기능 대체)
cart = st.multiselect("구매할 물건을 선택하세요 (여러 개 선택 가능):", items)

# 3. 계산 및 결과 출력
if st.button("결제하기"):
    total = 0

    # 장바구니에 담긴 물건들의 가격 합산
    for item in cart:
        idx = items.index(item)
        total += prices[idx]

    st.write(f"**총 결제 금액:** {total}원")

    # 잔액 비교 후 결과 출력
    if r >= total:
        st.success(f"구매완료 (남은 잔액: {r - total}원)")
    else:
        st.error("구매가 취소되었습니다 (잔액 부족)")