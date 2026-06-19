# BÁO CÁO KẾT QUẢ BENCHMARK MEMORY SYSTEMS

## 1. Phân tích kết quả tổng quan

Qua hai bài Test (`conversations.json` cho giao tiếp tiêu chuẩn và `advanced_long_context.json` cho giao tiếp siêu dài), chúng ta thấy rõ sự khác biệt trong cơ chế hoạt động của Baseline Agent (không có bộ nhớ dài hạn) và Advanced Agent (có Persistent Memory và Compact Memory).

### Vì sao Advanced có Recall tốt hơn Baseline (ở môi trường đa phiên)?
Trong file `conversations.json`, Advanced Agent đạt **Recall Rate 57.1%**, cao hơn Baseline (50.0%). 
- **Lý do:** Baseline Agent chỉ có *Short-term Memory* nằm trong giới hạn của một phiên làm việc (thread). Khi bước sang một phiên chat mới (Cross-session), Baseline "bị xoá trắng" và quên sạch thông tin. 
- Ngược lại, Advanced Agent sử dụng **Persistent Memory** (lưu vào file `User.md`). Nhờ đó, nó có thể đọc lại các fact đã trích xuất từ quá khứ (ví dụ: Tên, Nơi ở, Nghề nghiệp) để mang vào bối cảnh hiện tại và trả lời chính xác những câu hỏi gợi nhớ.

### Vì sao Advanced có thể tốn kém hơn ở hội thoại ngắn?
Dù được tối ưu, lượng **Completion Tokens** của Advanced Agent lại cao gấp nhiều lần Baseline (121,328 vs 47,276 ở file chuẩn).
- **Lý do:** Để duy trì bộ nhớ, Advanced Agent phải thực hiện các tác vụ "chạy ngầm" (Background Tasks) bao gồm: 
  1. Phân tích tin nhắn để trích xuất Facts (Entity Extraction).
  2. Tổng hợp, so sánh và Ghi đè vào file `User.md`.
  3. Thực hiện tóm tắt (Compaction) khi cần.
  Những lệnh gọi LLM ẩn này tiêu tốn một lượng lớn Completion Tokens ngay cả trong những hội thoại rất ngắn.

### Vì sao Compact Memory giúp Advanced có lợi thế lớn ở hội thoại dài?
Kết quả của `advanced_long_context.json` (hội thoại siêu dài) chứng minh sức mạnh thực sự của tính năng nén bộ nhớ (Compaction). 
- Baseline Agent tốn **80,902 Prompt Tokens** vì nó "nhồi nhét" toàn bộ lịch sử thô (Raw history) chưa qua xử lý vào mỗi câu hỏi. Độ dài lịch sử tăng theo cấp số cộng khiến số token bị phình to khủng khiếp.
- Trong khi đó, Advanced Agent chỉ tốn **32,894 Prompt Tokens** (Giảm hơn 60%). Lý do là khi Context vượt ngưỡng, Advanced đã kích hoạt **14 lần Compaction**, nén các hội thoại cũ lại thành một đoạn tóm tắt ngắn. Việc này giúp giảm tải đáng kể "gánh nặng" ngữ cảnh cho Prompt ở mỗi lượt chat.

### File Memory tăng trưởng ra sao và Rủi ro đi kèm là gì?
Ở bài test chuẩn, file `User.md` đã phình to lên gần **29KB (28,984 bytes)** với 62 lần thực hiện nén.
- **Tăng trưởng:** Dung lượng file không tăng nhanh như raw text nhưng nó sẽ liên tục tích luỹ các fact mới sau mỗi vòng lặp.
- **Rủi ro đi kèm:** 
  1. **Nhiễu loạn thông tin (Conflict Facts):** Nếu không có thuật toán giải quyết xung đột tốt, hệ thống sẽ lưu chồng chéo các thông tin mâu thuẫn, khiến LLM bối rối (Thể hiện rõ ở việc **Response Quality của Advanced bị tụt xuống Low** và Recall giảm mạnh ở bài stress test).
  2. **Memory Bloat:** Nếu file `User.md` lớn đến mức hàng MB, chính nó lại trở thành gánh nặng làm tăng Prompt Token.
  3. **Mất mát dữ liệu (Information Loss):** Quá trình nén (Compact) lịch sử quá nhiều lần sẽ làm "rơi rụng" các tiểu tiết, dẫn đến việc Agent có thể quên các chi tiết ngách khi ngữ cảnh quá dài.

--- 

**💡 Kết luận tổng thể:**
- **Baseline Agent:** Tiết kiệm chi phí ở các phiên chat ngắn, trả lời mượt mà, nhưng vô dụng nếu cần nhớ người dùng dài hạn.
- **Advanced Agent:** Là hệ thống buộc phải có cho các AI Assistant cá nhân (Personal Assistant). Dù tốn chi phí Token đầu ra (Completion) để suy luận duy trì bộ nhớ và có rủi ro nhiễu thông tin, nó lại tiết kiệm khổng lồ Token đầu vào (Prompt) khi người dùng giao tiếp lâu dài.
