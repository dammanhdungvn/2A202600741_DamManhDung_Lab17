# Chào mừng các bạn đến với Giai đoạn 2, Track 3, Day 17: Memory Systems for AI Agent

Trong Day 17 này, các bạn sẽ tập trung vào một câu hỏi rất thực tế: làm sao để AI agent **không chỉ trả lời tốt trong một lượt chat**, mà còn **nhớ đúng thông tin quan trọng qua nhiều phiên làm việc** mà vẫn kiểm soát được chi phí token.

Trong bài lab này, các bạn sẽ xây dựng và so sánh hai agent:

- `Baseline Agent`: chỉ có short-term memory trong cùng một thread
- `Advanced Agent`: có short-term memory, `User.md` bền vững, và compact memory để nén hội thoại dài

Mục tiêu cuối cùng không phải chỉ là “agent nhớ nhiều hơn”, mà là hiểu rõ trade-off giữa:

- độ nhớ dài hạn
- chất lượng phản hồi
- chi phí token
- độ phức tạp của hệ thống memory

## Các bạn sẽ làm gì trong track này?

Sau khi hoàn thành, các bạn cần có khả năng:

- phân biệt `short-term memory`, `persistent memory`, và `compact memory`
- xây dựng agent baseline và advanced trên cùng một benchmark
- lưu hồ sơ người dùng bằng `User.md`
- kích hoạt compact memory khi hội thoại dài vượt ngưỡng
- benchmark hai agent bằng cùng một bộ dữ liệu tiếng Việt
- đọc kết quả benchmark theo các chỉ số recall, token, memory growth, chất lượng phản hồi

## Cấu trúc codebase

Repo này được chia thành ba phần rõ ràng:

- `src/`: bản scaffold dành cho sinh viên, chứa pseudocode và TODO để hoàn thiện
- `data/`: dữ liệu benchmark ở root để dùng cho cả benchmark chuẩn và stress benchmark

## Provider hỗ trợ

Trong bản solved lab, runtime hỗ trợ các provider sau:

- `openai`
- `custom` (OpenAI-compatible base URL)
- `gemini`
- `anthropic`
- `ollama`
- `openrouter`

Điều này quan trọng vì memory system không nên bị khóa vào một provider duy nhất.

## Chỉ số benchmark cần hiểu

Khi hoàn thiện bài, benchmark nên cho các cột sau:

- `Agent tokens only`: token sinh ra trực tiếp trong hội thoại của agent
- `Prompt tokens processed`: lượng ngữ cảnh agent phải kéo theo qua các lượt
- `Cross-session recall`: khả năng nhớ facts qua thread hoặc session mới
- `Response quality`: chất lượng phản hồi
- `Memory growth (bytes)`: tốc độ phình của file memory
- `Compactions`: số lần compact memory đã nén lịch sử cũ

Điểm quan trọng nhất của track này là:

- ở hội thoại ngắn, `Advanced` có thể tốn hơn `Baseline` về token usage
- ở hội thoại rất dài, compact memory nên giúp `Advanced` xử lý ngữ cảnh hiệu quả hơn đáng kể + tiết kiệm usage.

## Cách dùng repo này

### 1. Setup môi trường

Các bạn cần chuẩn bị môi trường Python `>= 3.11` và cài các package cần thiết.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install langchain langgraph langchain-openai langchain-google-genai langchain-anthropic langchain-ollama langchain-openrouter python-dotenv tabulate pytest
```

### 2. Cấu hình Provider (Multi-Provider)

Hệ thống hỗ trợ chuyển đổi nhà cung cấp (Provider) cực kỳ linh hoạt chỉ bằng một biến duy nhất. Bạn hãy tạo (hoặc sửa) file `.env` tại thư mục gốc với nội dung:

```env
USE_PROVIDER=gemini  # Hoặc "qwen"

# Cấu hình cho Gemini (Hỗ trợ Proxy tương thích OpenAI)
GEMINI_API_KEY=your_gemini_or_proxy_key
GEMINI_BASE_URL=https://ai-gateway.antco.ai/v1
GEMINI_MODEL_NAME=gemini-3.1-flash-lite

# Cấu hình cho Qwen
QWEN_API_KEY=your_qwen_api_key
QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1
QWEN_MODEL_NAME1=qwen-plus
```

### 3. Chạy Unit Test (Bắt buộc kiểm tra trước khi chạy)

Theo đúng quy chuẩn, bạn phải chạy Unit Test và đảm bảo tất cả đều PASS trước khi khởi chạy hệ thống thật:

```bash
# Chạy Unit Test kiểm tra tính hợp lệ của Provider
pytest tests/test_provider.py -v

# Chạy Unit Test kiểm tra logic của các Agent (Baseline & Advanced)
pytest tests/test_agents.py -v
```

### 4. Chạy Benchmark (Chạy chính)

Sau khi các Test đã `PASS`, bạn chạy ứng dụng qua script benchmark. Hệ thống sẽ quét dữ liệu mẫu và so sánh khả năng nhớ của 2 Agent:

```bash
PYTHONPATH=. python src/benchmark/benchmark.py --data data/conversations.json
```

```bash
PYTHONPATH=. python src/benchmark/benchmark.py --data data/advanced_long_context.json
```

## Tài liệu nên đọc tiếp

- `Guide.md`: hướng dẫn từng bước để hoàn thành lab
- `Rubric.md`: tiêu chí chấm điểm và bonus

Track này được thiết kế để các bạn không chỉ “dùng agent”, mà còn bắt đầu nghĩ như một người thiết kế **memory system** cho agent production.
