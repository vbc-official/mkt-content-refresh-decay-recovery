#!/usr/bin/env python3
"""Python runner and input validator for mkt-content-refresh-decay-recovery."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "158",
  "slug": "mkt-content-refresh-decay-recovery",
  "title": "Làm mới bài viết tụt hạng (Content Decay) và hợp nhất từ khóa",
  "description": "Quy trình chẩn đoán nguyên nhân bài viết bị sụt giảm thứ hạng/lưu lượng truy cập theo thời gian (Content Decay), quyết định giữa giữ nguyên, cập nhật làm mới hay hợp nhất (Content Consolidation / Redirect 301) để khôi phục tăng trưởng SEO.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu Google Search Console",
      "detail": "So sánh Clicks, Impressions, CTR, Average Position của các URL trong 3 tháng gần nhất vs. cùng kỳ trước đó."
    },
    {
      "field": "Danh sách URL tụt hạng hoặc trùng lặp",
      "detail": "Các bài viết có lượt xem giảm > 20% hoặc nhiều URL cùng xuất hiện cho 1 từ khóa chính."
    },
    {
      "field": "Thông tin cập nhật mới của ngành",
      "detail": "Quy định pháp luật mới, bảng giá mới, tính năng mới hoặc số liệu năm hiện hành."
    },
    {
      "field": "Hồ sơ Backlink & Chuyển đổi của URL",
      "detail": "Số lượng backlink đang trỏ về từng URL và vai trò chuyển đổi (Lead/Đơn hàng) để quyết định giữ hay gộp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại hiện trạng và Chẩn đoán nguyên nhân tụt hạng",
      "actions": [
        "Lọc danh sách bài viết giảm Clicks/Impressions trên GSC; loại trừ yếu tố mùa vụ (Seasonality) bằng cách so sánh cùng kỳ năm trước.",
        "Kiểm tra 4 nguyên nhân chính: (1) Nội dung lỗi thời, (2) Đối thủ cập nhật bài tốt hơn, (3) Ý định tìm kiếm SERP thay đổi, (4) Bị bài viết khác trên cùng site ăn thịt từ khóa."
      ]
    },
    {
      "stepTitle": "Ra quyết định xử lý theo ma trận 4 hướng (Keep - Update - Merge - Prune)",
      "actions": [
        "Update (Làm mới): Bài vẫn đúng URL, có backlink/lịch sử tốt nhưng thông tin cũ -> Cập nhật nội dung.",
        "Merge (Hợp nhất): Có 2-3 bài cùng nhắm 1 Intent -> Gộp phần tinh túy nhất vào bài mạnh nhất (nhiều traffic/backlink hơn) và đặt Redirect 301 các bài phụ về bài chính."
      ]
    },
    {
      "stepTitle": "Thực thi làm mới nội dung theo dữ liệu GSC",
      "actions": [
        "Mở báo cáo Queries của chính URL đó trên GSC, tìm các từ khóa đang có nhiều Impressions ở vị trí 6-15 nhưng chưa được nhắc rõ trong bài để bổ sung thành H2/H3 mới.",
        "Cập nhật số liệu, ví dụ thực tế mới, làm mới hình ảnh, tối ưu lại Title/Meta tăng CTR và giữ nguyên URL cũ (trừ khi URL chứa năm cũ gây lỗi thời)."
      ]
    },
    {
      "stepTitle": "Cập nhật Liên kết nội bộ và Tín hiệu thời gian",
      "actions": [
        "Bổ sung 2-3 liên kết nội bộ từ các bài viết mới/mạnh trên site trỏ về bài vừa làm mới.",
        "Cập nhật ngày sửa đổi (`dateModified` trong Schema Article) khớp với ngày hiển thị trên giao diện và yêu cầu Google thu thập lại (Request Indexing) trên GSC."
      ]
    },
    {
      "stepTitle": "Theo dõi phục hồi sau 14-30 ngày",
      "actions": [
        "Ghi nhận mốc ngày cập nhật (Annotation) để so sánh hiệu quả trước/sau ở tuần thứ 2 và tuần thứ 4.",
        "Nếu bài vẫn không lên hạng dù nội dung đã tốt, kiểm tra lại yếu tố Technical hoặc bổ sung thêm Backlink chất lượng."
      ]
    }
  ],
  "rules": [
    "Quy tắc Giữ URL khi Refresh: Tuyệt đối không đổi URL của bài viết đang có lịch sử xếp hạng và backlink trừ khi bất khả kháng; nếu buộc phải đổi phải có 301 Redirect.",
    "Quy tắc Đổi ngày xuất bản: Chỉ cập nhật `datePublished` / `dateModified` khi thực sự thay đổi/bổ sung >= 20-30% giá trị nội dung mới, tránh đổi ngày giả tạo.",
    "Ngưỡng Ưu tiên Striking Distance: Tập trung làm mới trước các bài đang có từ khóa ở vị trí 4-15 với Impressions cao nhưng CTR thấp."
  ],
  "pitfalls": [
    "Chỉ sửa mỗi con số năm trong tiêu đề (từ 2024 thành 2026) mà không cập nhật nội dung bên trong.",
    "Xóa thẳng bài viết cũ tạo lỗi 404 làm mất toàn bộ sức mạnh backlink thay vì 301 Redirect về bài liên quan.",
    "Gộp bài nhưng quên chuyển hướng hoặc quên cập nhật các liên kết nội bộ cũ đang trỏ tới URL đã xóa."
  ],
  "checklist": [
    "Bảng Content Audit phân loại rõ hành động cho từng URL (Update / Merge + 301 / Keep / Prune).",
    "Bản phân tích từ khóa cơ hội (Impressions cao, hạng 5-15) trích xuất từ GSC cho từng bài cần làm mới.",
    "Nội dung bổ sung/cập nhật chi tiết kèm Title/Meta mới tối ưu CTR.",
    "Checklist nghiệm thu kỹ thuật (301 Redirect, `dateModified`, Internal Link, Request Indexing)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
