<!-- 
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: Thêm quy tắc sử dụng `uv venv` vào phần 5 (Nguyên lý Nâng cao và Xử lý Rủi ro).
- Added sections: N/A
- Removed sections: N/A
- Templates requiring updates:
  - .specify/templates/plan-template.md: ✅ updated
  - .specify/templates/tasks-template.md: ✅ updated
- Follow-up TODOs: None
-->

# Memory Systems for AI Agent Constitution

## 1. Mục tiêu và Tầm nhìn (Vision & Goals)
- Xây dựng một hệ thống kiến trúc bộ nhớ (Memory Architecture) cho AI Agent nhằm giải quyết bài toán: Nhớ thông tin chuẩn xác qua nhiều phiên làm việc mà vẫn tối ưu chi phí token.
- Hệ thống phải cho thấy rõ ràng sự đánh đổi (trade-offs) giữa độ dài ngữ cảnh lưu trữ, chất lượng phản hồi và chi phí hệ thống thông qua việc so sánh đối chiếu giữa 2 mô hình: Baseline Agent và Advanced Agent.

## 2. Nguyên tắc Kiến trúc mã nguồn (Codebase Architecture)
- **Kiến trúc hướng Chức năng (Feature-based/Module-based)**: Tạm biệt cấu trúc file phẳng (flat structure). Mỗi chức năng/thành phần cốt lõi phải được đặt trong một thư mục riêng biệt để đảm bảo tính đóng gói (encapsulation) và dễ dàng bảo trì. (Gợi ý cấu trúc: `src/config/`, `src/memory/`, `src/agents/baseline/`, `src/agents/advanced/`, `src/benchmark/` thay vì để tất cả file `.py` chung trong `src/`).
- **Độc lập Provider**: Thiết kế hệ thống không bị trói buộc (vendor lock-in) vào một nền tảng LLM duy nhất. Khả năng hỗ trợ `openai`, `gemini`, `anthropic`, v.v. phải được xử lý gọn gàng qua Interface/Config.

## 3. Nguyên tắc Phát triển và Kiểm thử (TDD & Quality Assurance)
Đây là những nguyên tắc BẤT DI BẤT DỊCH trong quá trình code:
- **Test-Driven Development (TDD)**: Suy nghĩ và viết Unit Test trước khi implement bất kỳ chức năng hay task nào. Quá trình viết test chính là quá trình phân tích thiết kế logic.
- **Pass 100% Tests**: Một task chỉ được coi là "Done" (Hoàn thành) khi phần code đã được viết xong và Pass toàn bộ Unit Test đi kèm.
- **Không nhượng bộ với "Test Bẩn"**:
  - Unit test phải được thiết kế tốt, phủ sóng các trường hợp thực tế (Happy path, Edge cases, Error handling).
  - Tuyệt đối KHÔNG bịa test (viết test vô nghĩa chỉ để tăng coverage).
  - Tuyệt đối KHÔNG gian lận (hard-code kết quả trong source code để lừa qua mặt test).
  - Hạn chế lạm dụng mock nếu có thể test được logic cốt lõi. Test hành vi của Agent phải phản ánh đúng cách memory vận hành.

## 4. Các Ràng buộc về Chức năng cốt lõi (Core Feature Constraints)
- **Sự ngây thơ của Baseline Agent**: Baseline Agent bắt buộc phải "ngây thơ" đúng nghĩa. Nó chỉ được nhớ trong phạm vi thread hiện tại, tuyệt đối không được "vô tình" đọc file hay nhớ thông tin qua phiên làm việc mới để gian lận recall.
- **Tính toàn vẹn của Advanced Agent**: Phải tích hợp đủ 3 lớp memory: Short-term (trong phiên), Persistent (`User.md`), và Compact (Tóm tắt khi quá tải).
- **Hệ thống Benchmark trung thực**: Đo lường phải phản ánh đúng bản chất kỹ thuật. Nếu chi phí token của Advanced đắt hơn ở giai đoạn đầu, hệ thống benchmark phải thể hiện đúng điều đó mà không che giấu. Các chỉ số về token, recall rate và memory size phải được track minh bạch.

## 5. Nguyên lý Nâng cao và Xử lý Rủi ro (Bonus & Handling Constraints)
Áp dụng khi tối ưu cho mốc điểm 90-100:
- Luôn kiểm soát sự phình to của file lưu trữ (`User.md`).
- Xử lý mâu thuẫn thông tin (Conflict handling): Khi user cập nhật thông tin mới (VD: "Tôi đã chuyển nhà từ Hà Nội sang TP.HCM"), Agent phải cập nhật thay vì ghi chú thêm thông tin gây mâu thuẫn.
- **Quản lý Package**: Sử dụng `uv venv` để quản lý package python, sử dụng `venv` trước khi chạy script.

## Governance
This Constitution supersedes all other practices for the project. All code reviews and pull requests must verify compliance with these principles.

**Version**: 1.1.0 | **Ratified**: 2026-06-19 | **Last Amended**: 2026-06-19
