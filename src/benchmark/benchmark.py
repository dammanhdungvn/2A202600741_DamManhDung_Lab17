import os
import shutil
import json
import argparse
from typing import List, Dict, Any
from pathlib import Path
from rich.console import Console
from rich.table import Table
from src.agents.baseline.agent_baseline import BaselineAgent
from src.agents.advanced.agent_advanced import AdvancedAgent
from src.config.config import config, logger
from src.memory.profile_store import UserProfileStore

console = Console()

def load_data(file_path: str) -> List[Dict[str, Any]]:
    path = Path(file_path)
    if not path.exists():
        console.print(f"[bold red]Lỗi: Không tìm thấy file {file_path}[/bold red]")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def check_recall(answer: str, expected_contains: List[str]) -> bool:
    answer_lower = answer.lower()
    for kw in expected_contains:
        if kw.lower() not in answer_lower:
            return False
    return True

def run_benchmark(data_path: str):
    console.print(f"\n[bold cyan]🚀 BẮT ĐẦU CHẠY BENCHMARK VỚI DATA: {data_path}...[/bold cyan]")
    
    datasets = load_data(data_path)
    if not datasets:
        return

    if os.path.exists("memory_data"):
        shutil.rmtree("memory_data")
        
    store = UserProfileStore()
    
    total_bl_prompt = 0
    total_bl_comp = 0
    total_adv_prompt = 0
    total_adv_comp = 0
    total_mem_growth = 0
    total_compactions = 0
    
    bl_recall_pass = 0
    adv_recall_pass = 0
    total_questions = 0
    
    for dataset in datasets:
        user_id = dataset.get("user_id", "user_bm")
        turns = dataset.get("turns", [])
        recall_questions = dataset.get("recall_questions", [])
        
        console.print(f"\n[bold yellow]--- Processing User: {user_id} ---[/bold yellow]")
        
        baseline = BaselineAgent()
        adv = AdvancedAgent()
        
        for i, q in enumerate(turns):
            console.print(f"\n[bold magenta]Vòng {i+1}:[/bold magenta] {q[:100]}...")
            import time
            baseline.reply(user_id, q)
            time.sleep(1)
            adv.reply(user_id, q)
            time.sleep(1)
            
        console.print(f"\n[bold cyan]--- Testing Recall for User: {user_id} ---[/bold cyan]")
        
        # Test Recall
        for q_obj in recall_questions:
            q = q_obj.get("question", "")
            expected = q_obj.get("expected_contains", [])
            total_questions += 1
            
            bl_ans = baseline.reply(user_id, q)
            time.sleep(1)
            adv_ans = adv.reply(user_id, q)
            time.sleep(1)
            
            if check_recall(bl_ans, expected): bl_recall_pass += 1
            if check_recall(adv_ans, expected): adv_recall_pass += 1
            
        # Accumulate metrics
        bl_usage = baseline.get_token_usage()
        adv_usage = adv.get_token_usage()
        
        total_bl_prompt += bl_usage["prompt_tokens"]
        total_bl_comp += bl_usage["completion_tokens"]
        total_adv_prompt += adv_usage["prompt_tokens"]
        total_adv_comp += adv_usage["completion_tokens"]
        
        total_mem_growth += store.file_size(user_id)
        total_compactions += adv.compactor.compaction_count if hasattr(adv, 'compactor') else 0
    
    bl_recall_rate = (bl_recall_pass / total_questions * 100) if total_questions > 0 else 0
    adv_recall_rate = (adv_recall_pass / total_questions * 100) if total_questions > 0 else 0

    table = Table(title=f"Kết quả Benchmark Memory Systems - {Path(data_path).name}")
    table.add_column("Chỉ số", style="cyan", no_wrap=True)
    table.add_column("Baseline Agent", style="magenta")
    table.add_column("Advanced Agent", style="green")
    
    table.add_row("Prompt Tokens", str(total_bl_prompt), str(total_adv_prompt))
    table.add_row("Completion Tokens", str(total_bl_comp), str(total_adv_comp))
    table.add_row("Recall Rate", f"{bl_recall_rate:.1f}%", f"{adv_recall_rate:.1f}%")
    table.add_row("Response Quality", "Low" if bl_recall_rate < 50 else "High", "High" if adv_recall_rate >= 80 else "Low")
    table.add_row("Memory Growth (bytes)", "0", str(total_mem_growth))
    table.add_row("Compactions", "0", str(total_compactions))
    
    console.print(table)
    console.print("[bold cyan]✅ BENCHMARK HOÀN TẤT![/bold cyan]")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI Agent Memory System Benchmark")
    parser.add_argument("--data", type=str, default="data/conversations.json", help="Path to the JSON dataset file")
    args = parser.parse_args()
    
    run_benchmark(args.data)
