<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-content-refresh-decay-recovery.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-content-refresh-decay-recovery'
)

$ErrorActionPreference = 'Stop'
$SkillId = '158'
$SkillSlug = 'mkt-content-refresh-decay-recovery'
$RepoUrl = 'https://github.com/vbc-official/mkt-content-refresh-decay-recovery.git'

$RequiredInputs = @(
    @{ Field = 'Dữ liệu Google Search Console'; Detail = 'So sánh Clicks, Impressions, CTR, Average Position của các URL trong 3 tháng gần nhất vs. cùng kỳ trước đó.' },
    @{ Field = 'Danh sách URL tụt hạng hoặc trùng lặp'; Detail = 'Các bài viết có lượt xem giảm > 20% hoặc nhiều URL cùng xuất hiện cho 1 từ khóa chính.' },
    @{ Field = 'Thông tin cập nhật mới của ngành'; Detail = 'Quy định pháp luật mới, bảng giá mới, tính năng mới hoặc số liệu năm hiện hành.' },
    @{ Field = 'Hồ sơ Backlink & Chuyển đổi của URL'; Detail = 'Số lượng backlink đang trỏ về từng URL và vai trò chuyển đổi (Lead/Đơn hàng) để quyết định giữ hay gộp.' }
)
$Checklist = @(
    'Bảng Content Audit phân loại rõ hành động cho từng URL (Update / Merge + 301 / Keep / Prune).',
    'Bản phân tích từ khóa cơ hội (Impressions cao, hạng 5-15) trích xuất từ GSC cho từng bài cần làm mới.',
    'Nội dung bổ sung/cập nhật chi tiết kèm Title/Meta mới tối ưu CTR.',
    'Checklist nghiệm thu kỹ thuật (301 Redirect, `dateModified`, Internal Link, Request Indexing).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Làm mới bài viết tụt hạng (Content Decay) và hợp nhất từ khóa'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
