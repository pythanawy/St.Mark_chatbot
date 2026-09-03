<#
    test_backend.ps1

    Quick health check for the live Vercel backend.
    Run it any time you want to confirm the bot is actually up and
    answering correctly — before a demo, after a redeploy, whenever.

    Usage:
        .\test_backend.ps1
        .\test_backend.ps1 -Url "https://a-different-deploy.vercel.app"
#>

param(
    [string]$Url = "https://st-mark-chatbot.vercel.app"
)

# Fixes Arabic text displaying as garbage in the PowerShell console.
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "Testing: $Url" -ForegroundColor Cyan
Write-Host ""

# ---------------------------------------------------------------
# 1. Health check
# ---------------------------------------------------------------
Write-Host "1. Health check (GET /)" -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "$Url/" -Method Get
    $health | Format-List

    if ($health.api_key_set -eq $true) {
        Write-Host "   PASS - API key is set" -ForegroundColor Green
    } else {
        Write-Host "   FAIL - api_key_set is false. Check Vercel's Environment Variables." -ForegroundColor Red
    }

    if ($health.knowledge_base_chars -gt 0) {
        Write-Host "   PASS - knowledge base loaded ($($health.knowledge_base_chars) chars)" -ForegroundColor Green
    } else {
        Write-Host "   FAIL - knowledge_base_chars is 0. knowledge_base.md may be missing." -ForegroundColor Red
    }
} catch {
    Write-Host "   FAIL - could not reach the health endpoint at all." -ForegroundColor Red
    Write-Host "   $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""

# ---------------------------------------------------------------
# 2. Real chat question, in Arabic
# ---------------------------------------------------------------
Write-Host "2. Chat test (POST /chat)" -ForegroundColor Yellow
$question = "امتي القداس؟"
Write-Host "   Question: $question"

try {
    $body = @{ message = $question } | ConvertTo-Json
    $response = Invoke-RestMethod -Uri "$Url/chat" -Method Post -Body $body -ContentType "application/json; charset=utf-8"
    Write-Host ""
    Write-Host "   Reply:" -ForegroundColor Green
    Write-Host "   $($response.reply)"
} catch {
    Write-Host "   FAIL - chat request failed." -ForegroundColor Red
    Write-Host "   $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Write-Host "Done." -ForegroundColor Cyan
