\# Lab 03 – Câu hỏi thảo luận



\### 1. Merge base là gì?



Merge base là commit chung gần nhất của hai nhánh Git. Git sử dụng commit này để xác định những thay đổi cần kết hợp khi thực hiện merge.



\### 2. Tại sao nên dùng revert thay vì reset trên master và release/\*?



Vì master và release là các nhánh dùng chung. Revert tạo một commit mới để đảo ngược thay đổi, giữ nguyên lịch sử Git và không ảnh hưởng đến lịch sử của những người khác. Reset có thể viết lại lịch sử commit, gây mất đồng bộ khi nhiều người cùng làm việc.

