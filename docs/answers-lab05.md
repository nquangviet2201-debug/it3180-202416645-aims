\# Lab 05 - Câu hỏi thảo luận



\## 1. Ưu và nhược điểm của Upstream First so với Release First?



\*\*Upstream First:\*\*

\- Ưu điểm: Sửa lỗi trên nhánh chính trước, sau đó cherry-pick sang các nhánh release. Tránh phải sửa lỗi nhiều lần.

\- Nhược điểm: Có thể xảy ra conflict hoặc lỗi không tương thích khi cherry-pick sang phiên bản cũ.



\*\*Release First:\*\*

\- Ưu điểm: Sửa lỗi trực tiếp trên nhánh release, giúp phát hành bản vá khẩn cấp nhanh chóng.

\- Nhược điểm: Dễ quên lan truyền bản sửa sang nhánh chính và các nhánh release khác.



\## 2. Nếu quên lan truyền bản sửa sang release/lab05, lệnh nào ở Phần F sẽ phát hiện?



Sử dụng lệnh:



```bash

git merge-base --is-ancestor <commit-fix> release/lab05

echo $LASTEXITCODE

