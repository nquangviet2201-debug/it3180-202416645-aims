# Câu hỏi thảo luận – Lab 01

### 1. Vì sao dùng `git mv`?

`git mv` giúp di chuyển hoặc đổi tên file và tự động đưa thay đổi vào Staging Area. Git có thể nhận diện file được di chuyển thông qua nội dung, giúp lịch sử thay đổi của file được theo dõi rõ ràng hơn.

### 2. `release/lab01` có phải baseline không?

Có. `release/lab01` là nhánh lưu lại phiên bản hoàn thành Lab 01, được tạo từ `master`. Đây là mốc phiên bản dùng để nộp và đối chiếu kết quả của bài thực hành.

### 3. Vì sao không commit thẳng vào master dù làm một mình?

Sử dụng nhánh riêng giúp tách biệt công việc, dễ kiểm tra thay đổi thông qua Pull Request trước khi hợp nhất vào `master`. Cách làm này giúp duy trì lịch sử rõ ràng, hạn chế lỗi và tuân thủ quy trình làm việc nhóm.