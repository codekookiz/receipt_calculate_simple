import streamlit as st
from datetime import datetime
from typing import List

from ocr import extract_total_from_image


def render_calc_page():
    st.caption(
        "여러 장의 영수증 이미지를 업로드하면 총 합계를 계산합니다."
    )

    st.divider()

    uploaded_files = st.file_uploader(
        "📤 영수증 이미지 업로드",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        help="여러 장의 영수증을 한 번에 업로드할 수 있습니다."
    )

    btn_col1, btn_col2, btn_col3 = st.columns([1, 2, 1])
    with btn_col2:
        run_button = st.button("▶️ 합계 계산", use_container_width=True)

    if not run_button:
        return

    if not uploaded_files:
        st.warning("영수증 이미지를 하나 이상 업로드하세요.")
        return

    image_bytes_list: List[bytes] = [file.read() for file in uploaded_files]

    with st.spinner("영수증을 분석 중입니다..."):
        totals = []
        details_list = []
        for img in image_bytes_list:
            amount, info = extract_total_from_image(img)
            totals.append(amount)
            details_list.append(info)

        total_amount = sum(totals)

    st.subheader("📊 계산 결과")
    st.markdown(
        f"""
        <div style="padding: 18px; border-radius: 14px; background-color: #ffffff; border: 1px solid #eee; box-shadow: 0 6px 18px rgba(0,0,0,0.04);">
            <div style="display:flex; align-items:center; justify-content:space-between; gap: 24px;">
                <div style="min-width:120px;">
                    <div style="font-size:0.95rem; color:#666; margin-bottom:6px;">영수증 수</div>
                    <div style="font-size:1.2rem; font-weight:600; color:#222;">{len(image_bytes_list)}장</div>
                </div>
                <div style="flex:1; text-align:right;">
                    <div style="font-size:0.95rem; color:#666;">총 합계</div>
                    <div style="font-size:2rem; font-weight:800; color:#111; margin-top:6px;">{total_amount:,} 원</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    # ---------- 개별 이미지 및 추출 금액 표시 ----------
    st.subheader("🖼️ 업로드 이미지 및 추출 금액")
    st.markdown("이미지별로 추출된 금액을 확인하세요.")

    cols = st.columns(3, gap="large")
    for idx, (img, amount) in enumerate(zip(image_bytes_list, totals)):
        info = details_list[idx] if idx < len(details_list) else {"items": [], "method": "none", "debug": ""}
        with cols[idx % 3]:
            filename = uploaded_files[idx].name if hasattr(uploaded_files[idx], "name") else f"영수증 {idx+1}"
            # Card container
            st.markdown(
                """
                <div style="padding:10px; border-radius:10px; border:1px solid #eee; background:#fff; margin-bottom:12px; display:flex; flex-direction:column; align-items:center;">
                """,
                unsafe_allow_html=True
            )

            st.image(img, use_column_width=True)

            amount_text = f"{amount:,} 원" if amount > 0 else "금액 감지 실패"
            # Show filename and main amount
            st.markdown(
                f"""
                <div style="width:100%; margin-top:8px; text-align:center;">
                    <div style="font-size:0.95rem; color:#333; font-weight:600;">{filename}</div>
                    <div style="font-size:1rem; color:#0070f3; font-weight:700; margin-top:4px;">{amount_text}</div>
                </div>
                """,
                unsafe_allow_html=True
            )