# 🔧 Python File Automation Tool

Python을 이용해 **폴더 내 파일 이름을 자동으로 일괄 변경**하는 스크립트입니다.  
반복적이고 시간이 많이 걸리는 작업을 자동화하기 위해 제작했습니다.

---

## 📌 주요 기능

- 현재 작업 폴더(auto_test)의 모든 파일 목록을 조회
- 파일명을 순차적으로 `new_file_1`, `new_file_2`, … 형태로 자동 정렬  
- 이미 변환된 파일(`new_file_~`)은 중복 없이 건너뛰기 처리
- 확장자(.txt, .py 등) 보존
- 중복 처리 로직으로 기존 파일 덮어쓰기 방지

---

## 🚀 사용 방법

1. 스크립트를 원하는 폴더에 넣고  
2. 해당 폴더에서 PowerShell 또는 CMD 실행  
3. 다음 명령어 입력:

```bash
python rename_files.py

---

## 📂 예시 결과

변경 전: 
log1.txt
623.txt
12412.txt

변경 후:
new_file_1.txt
new_file_2.txt
new_file_3.txt

---

## 🛠 기술 스택

Python 3.12
OS 모듈 기반 파일 처리
GitHub 버전 관리

---

## 👤 Author

scott94-vvs
OTA/CCU 검증 업무, Python 자동화 스크립트 제작 경험
향후 검증 + 툴 개발 포지션을 위한 포트폴리오 프로젝트

---
