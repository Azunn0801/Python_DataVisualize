import requests

url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'
headers = {'Accept': 'application/vnd.github.v3+json'}

print("Đang gọi API tới GitHub...")
r = requests.get(url, headers=headers)

print(f"Status code: {r.status_code}")

response_dict = r.json()
print(f"Tổng số kho chứa tìm thấy: {response_dict['total_count']}")

repo_dicts = response_dict['items']
print(f"Số lượng kho chứa được tải về: {len(repo_dicts)}")

repo_dict = repo_dicts[0]
print("\nThông tin dự án Top 1:")
print(f"Tên: {repo_dict['name']}")
print(f"Chủ sở hữu: {repo_dict['owner']['login']}")
print(f"Số sao: {repo_dict['stargazers_count']}")
print(f"Kho chứa: {repo_dict['html_url']}")