import streamlit as st

st.set_page_config(page_title="채무·압류 점검", layout="centered")
st.title("지급명령·압류·추심 점검")

q1 = st.radio("1. 지급명령을 받으셨습니까?", ["예", "아니오"])
if q1 == "예":
    st.info("2주 내 이의신청 기한을 확인하세요. (정본 송달일 기준)")
else:
    st.info("2주 내 이의신청 기한 대상은 아닙니다. (단, 소장·판결문 등 다른 송달 여부 확인)")

q2 = st.radio("2. 재산명시와 지급명령이 같이 왔습니까?", ["예", "아니오"])
if q2 == "예":
    st.warning("집행권원·확정 여부 확인 필요: 지급명령 이의신청 후 재산명시 기각/취소·정지 검토")
else:
    st.warning("재산명시 단독 진행 가능성: 감치 위험 대비해 재산명시 기일 출석(또는 정지·취소 확인)")

q3 = st.radio("3. 새도약기금 채무입니까?", ["예", "아니오"])
if q3 == "예":
    status = st.radio("심사상태가 소각완료/종결(기타면제)이고 해당 계좌 연결 압류입니까?", ["예", "아니오"])
    if status == "예":
        st.success("새도약기금 연계 법조치 해제 및 비용 지원 대상 여부 확인 (1660-0705)")
    else:
        st.info("소각/종결 확정 및 사건 연결성 확인 후 지원 가능 여부 재검토")
else:
    st.info("새도약기금 지원 대상 아님: 자비 해제신청 또는 별도 구제(법률구조공단 등) 검토")

st.subheader("4. 압류 생계비 기준 확인")
seized = st.number_input("압류된 금액(원)", min_value=0, step=10000, value=0)
limit = st.number_input("생계비 보호 기준액(원)", min_value=0, step=10000, value=0)
if seized <= limit:
    st.success("생계비 기준 이하: 전액 해제(압류취소) 신청 검토")
else:
    excess = seized - limit
    st.warning(f"생계비 기준 초과({excess:,}원): 보호 한도({limit:,}원) 범위 내 일부 해제/범위변경 검토")

q5 = st.radio("5. 추심업체의 정당한 권원(위임·양도통지 등)이 확인됩니까?", ["예", "아니오"])
if q5 == "예":
    transferred = st.radio("해당 채권이 제3자에게 양도되었습니까?", ["예", "아니오"])
    if transferred == "예":
        notice_ok = st.radio("양수인의 적법한 양도통지·권원 증빙이 확인됩니까?", ["예", "아니오"])
        if notice_ok == "예":
            st.warning("기존 업체 추심 불가: 양수인 측 권원·소멸시효·면책 여부 대조 후 대응")
        else:
            st.warning("기존·신규 업체 모두 추심 보류: 양도통지 및 권원 서면 증빙 요구")
    else:
        st.info("권원 확인됨: 채권액·소멸시효·면책(소각) 여부 대조 후 대응")
else:
    st.error("추심 불가(권원 미확인): 서면 증빙 요구 및 추심 중단 요청, 위법 시 신고 검토")
