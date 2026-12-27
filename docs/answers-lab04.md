\# Câu hỏi thảo luận Lab 04



\## 1. Tại sao không merge nhánh release/\* vào master? So sánh với GitFlow.



Trong bài thực hành này, nhánh `release/\*` được tạo để lưu trữ và đóng băng phiên bản đã phát hành. Sau khi tạo tag và GitHub Release, nhánh này không tiếp tục phát triển.



Nhánh `master` vẫn được sử dụng để phát triển các chức năng mới. Vì vậy, không cần merge nhánh `release/\*` trở lại `master` nếu không có thay đổi cần đồng bộ.



Trong GitFlow, nhánh `release` thường được merge vào cả `main` và `develop` sau khi phát hành để đồng bộ các thay đổi sửa lỗi trong quá trình chuẩn bị release.



\## 2. Tại sao sử dụng phiên bản 1.0.0 thay vì 0.4.0?



Theo quy tắc Semantic Versioning (MAJOR.MINOR.PATCH), phiên bản `1.0.0` thể hiện phần mềm đã đạt trạng thái ổn định và sẵn sàng phát hành chính thức.



Trong khi đó, phiên bản `0.4.0` vẫn thuộc giai đoạn phát triển ban đầu, chưa khẳng định tính ổn định của phần mềm.



Vì vậy, sử dụng `1.0.0` phù hợp khi dự án đã hoàn thành các chức năng chính và sẵn sàng phát hành phiên bản ổn định.

