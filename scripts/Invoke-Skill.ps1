<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-labor-contract-drafting.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-labor-contract-drafting'
)

$ErrorActionPreference = 'Stop'
$SkillId = '051'
$SkillSlug = 'hr-labor-contract-drafting'
$RepoUrl = 'https://github.com/vbc-official/hr-labor-contract-drafting.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin người sử dụng lao động'; Detail = 'Tên công ty, mã số thuế, địa chỉ trụ sở, người đại diện theo pháp luật hoặc người được ủy quyền ký.' },
    @{ Field = 'Thông tin người lao động'; Detail = 'Họ tên, ngày sinh, số CCCD/hộ chiếu, địa chỉ thường trú, trình độ chuyên môn.' },
    @{ Field = 'Loại HĐLĐ và thời hạn'; Detail = 'HĐLĐ không xác định thời hạn hoặc xác định thời hạn (ghi rõ số tháng, tối đa 36 tháng).' },
    @{ Field = 'Công việc, địa điểm, thu nhập'; Detail = 'Chức danh, mô tả công việc, địa điểm làm việc, mức lương chính, phụ cấp lương, các khoản bổ sung khác và kỳ trả lương.' },
    @{ Field = 'Thời giờ làm việc và chế độ'; Detail = 'Giờ làm việc/ngày, ngày nghỉ hàng tuần, phép năm, tỷ lệ đóng BHXH/BHYT/BHTN và trang bị bảo hộ (nếu có).' }
)
$Checklist = @(
    'Bản dự thảo HĐLĐ hoàn chỉnh (hoặc Phụ lục HĐLĐ) đúng mẫu pháp luật hiện hành.',
    'Bảng phân tách cơ cấu lương - phụ cấp - khoản bổ sung phục vụ tính lương và BHXH.',
    'Phiếu kiểm tra điều khoản vô hiệu (0 lỗi vi phạm Điều 15, Điều 17, Điều 49 BLLĐ 2019).',
    'Biên bản giao nhận 01 bản HĐLĐ cho người lao động và cập nhật sổ quản lý lao động.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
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
