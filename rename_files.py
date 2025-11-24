import os

folder_path = os.getcwd()
files = os.listdir(folder_path)

# 이미 존재하는 new_file_x의 최대 번호 찾기
existing_numbers = []
for f in files:
    name, ext = os.path.splitext(f)
    if name.startswith("new_file_"):
        try:
            num = int(name.replace("new_file_", ""))
            existing_numbers.append(num)
        except:
            pass

start_num = max(existing_numbers) + 1 if existing_numbers else 1

# 기존 파일들 이름 변경
for index, file_name in enumerate(files, start=start_num):
    if file_name.startswith("new_file_"):
        continue  # 기존 변환된 파일은 건너뛰기

    name, ext = os.path.splitext(file_name)
    new_name = f"new_file_{index}{ext}"

    old_path = os.path.join(folder_path, file_name)
    new_path = os.path.join(folder_path, new_name)

    os.rename(old_path, new_path)

print("중복 없이 파일 이름 정리 완료!")
