# Answers – Lab 02

## 1. Vì sao cần đồng bộ master trước khi tạo Pull Request?

Để cập nhật những thay đổi mới nhất từ master, phát hiện xung đột sớm và đảm bảo tính năng hoạt động với phiên bản mới nhất của dự án.

## 2. Khi nào không nên sử dụng Rebase?

Không nên rebase các nhánh đã được chia sẻ và nhiều người cùng sử dụng vì rebase làm thay đổi lịch sử commit, có thể gây khó khăn cho những người khác.

## 3. Sự khác nhau giữa feature/* và topic/*?

- feature/*: Dùng để phát triển chức năng mới của phần mềm.
- topic/*: Dùng cho các công việc theo chủ đề như tài liệu, cấu hình hoặc cải tiến quy trình.