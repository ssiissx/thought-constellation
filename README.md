# 생각의 별자리 (모바일)

철학·심리학 인물 149명의 사상, 일화, 개념을 한 사람씩 읽는 도감 웹앱입니다.

- 열기: https://ssiissx.github.io/thought-constellation/
- 폰에서 열고 "홈 화면에 추가"하면 오프라인에서도 앱처럼 쓸 수 있어요.
- 초상 사진은 위키미디어 공용 이미지이며 출처는 앱의 설정 → 사진 출처에 있습니다.

## 최근 본 인물 목록과 기록 삭제

분야 필터 끝의 최근 본 인물에서 최대 12명을 다시 열 수 있습니다. 같은 인물은 맨 앞으로 이동합니다. 기록 지우기는 이어 보기와 최근 목록만 비우고 갈피는 유지합니다. 기록은 이 브라우저에 저장됩니다.

### 모바일 동작 확인

저장소 루트에서 Python과 Chromium으로 실행합니다.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/mobile.py
```
