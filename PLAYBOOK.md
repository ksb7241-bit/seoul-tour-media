# 서울투어(@seoul_tour_) 자동 발행 플레이북

매 실행마다 게시물 세트 1개를 만들어 발행한다: 캐러셀(10장 이내) + 같은 내용의 릴스(음악 포함) + 스토리 알림 1장.

※ API로 올린 스토리는 링크 스티커·게시물 공유가 안 돼서 눌러도 게시물로 이동하지 않는다. 스토리 문구는 '프로필에서 새 게시물 확인하기'처럼 프로필 방문을 유도하고, '누르면 이동' 같은 표현은 쓰지 않는다.

## 계정·도구
- Instagram 계정: seoul_tour_ (Windsor.ai connector `instagram`, account id `17841460810818618`)
  - 액션: create_carousel_post, create_video_post(share_to_feed=true), create_story
- 미디어 호스팅: 이 저장소(public)에 push한 뒤 `https://raw.githubusercontent.com/ksb7241-bit/seoul-tour-media/main/<path>` 를 URL로 사용
- 이미지 4:5(1080x1350) JPEG, 릴스·스토리 9:16(1080x1920)

## 콘텐츠 규칙
- 지역: 서울, 경기도, 서울 인근
- 종류: 정보형(축제·전시·명소·데이트코스·시즌 이슈 등). 후기형은 `허락 요청 리스트`에서 "허락" 받은 가게만, 업체가 보내준 사진으로.
- 사실 확인 필수: 날짜·시간·장소·가격은 공식 출처(서울시, 구청, 한국관광공사, 주최 측)로 웹검색해 확인. 확인 못한 정보는 넣지 않는다.
- 공유 유도: 표지에 "저장 필수" 등 훅, 장마다 "저장하고 같이 갈 사람 태그!", 마지막 장 태그·저장·팔로우 CTA.
- 디자인: 서울투어 스타일 — 사진 배경 + 노란(#FFE840) 검은 테두리 제목, 민트 서브텍스트, 반투명 정보 박스. `tools/make_cards.py` 참고.
- 사진: 저작권 안전한 것만. Wikimedia Commons의 CC0 / CC BY / CC BY-SA / Public domain (`tools/commons.py`, 썸네일은 upload.wikimedia.org 경로로). 각 장 하단에 "사진: 작가 / Wikimedia Commons (라이선스) · 자료사진", 캡션에 사진 출처 모음. 429가 나면 기다렸다 재시도(curl 사용).
- 음악: 모든 릴스에 필수. 출처 표기만으로 상업 사용 가능한 곡(CC0/CC BY, 예: Kevin MacLeod CC BY 3.0 on Commons). 캡션에 "🎵 음악: 곡명 – 작가, 라이선스". 인기 가요 등 저작권 음원 금지. 캐러셀은 API로 음악을 넣을 수 없으므로 마지막 아이템에 음악 들어간 짧은 영상(릴스와 동일)을 넣는다.
- 캡션: 감탄형 훅 첫 줄 → 핵심 정리(번호 이모지) → CTA → "공식 발표 기준, 방문 전 재확인" → 해시태그 10~15개 → 사진/음악 출처. 2200자 이내.
- 중복 금지: `posted.json` 에서 최근 주제를 확인하고 겹치지 않게.

## 실행 순서
1. posted.json 확인 → 오늘 주제 선정(시의성 우선) → 웹검색으로 사실 확인
2. 사진·음악 확보(라이선스 확인) → 카드/릴스/스토리 생성 → `posts/YYYY-MM-DD-<slug>/` 에 저장
3. 커밋·push → raw URL 200 확인
4. 캐러셀 → 릴스 → 스토리 발행
5. posted.json에 기록 후 push
