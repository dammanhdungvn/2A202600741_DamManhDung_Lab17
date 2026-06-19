import pytest
import os
from src.config.config import logger
from src.memory.profile_store import UserProfileStore
from src.agents.baseline.agent_baseline import BaselineAgent
from src.agents.advanced.agent_advanced import AdvancedAgent

def test_environment_setup():
    logger.info("[bold magenta]Running basic environment test...[/bold magenta]", extra={"markup": True})
    assert True

def test_user_profile_store(tmp_path):
    store = UserProfileStore(base_dir=tmp_path)
    store.write_text("user1", "Name: Alice\nLocation: Hanoi")
    assert "Alice" in store.read_text("user1")
    store.edit_text("user1", "Name: Alice\nLocation: HCM")
    assert "HCM" in store.read_text("user1")

def test_cross_session_recall(tmp_path):
    logger.info("[bold magenta]Testing Cross-Session Recall...[/bold magenta]", extra={"markup": True})
    store = UserProfileStore(base_dir=tmp_path)
    
    baseline = BaselineAgent()
    advanced = AdvancedAgent(profile_store=store)
    
    # Session 1
    logger.info("Session 1: Providing facts...")
    baseline.reply("user_bl", "My name is Bob.")
    advanced.reply("user_adv", "My name is Charlie.")
    
    # Session 2 (New thread)
    logger.info("Session 2: Checking recall...")
    baseline_2 = BaselineAgent()
    adv_2 = AdvancedAgent(profile_store=store)
    
    resp_bl = baseline_2.reply("user_bl", "What is my name?")
    assert "Bob" not in resp_bl # Baseline shouldn't remember
    
    resp_adv = adv_2.reply("user_adv", "What is my name?")
    assert "Charlie" in resp_adv # Advanced should remember

def test_compaction_trigger(tmp_path):
    logger.info("[bold magenta]Testing Compaction Trigger...[/bold magenta]", extra={"markup": True})
    store = UserProfileStore(base_dir=tmp_path)
    adv = AdvancedAgent(profile_store=store)
    
    # Simulate long conversation
    for i in range(12):
        adv.reply("user_compact", f"This is a long message to simulate context window filling {i}. " * 30)
        
    assert hasattr(adv, 'compactor')
    assert adv.compactor.compaction_count > 0

def test_prompt_load_reduction(tmp_path):
    store = UserProfileStore(base_dir=tmp_path)
    baseline = BaselineAgent()
    adv = AdvancedAgent(profile_store=store)
    
    for i in range(8):
        msg = f"Long context message {i} " * 50
        baseline.reply("user_bl", msg)
        adv.reply("user_adv", msg)
        
    bl_tokens = baseline.get_token_usage()["prompt_tokens"]
    adv_tokens = adv.get_token_usage()["prompt_tokens"]
    
    logger.info(f"Baseline tokens: {bl_tokens}, Advanced tokens: {adv_tokens}")
    assert adv_tokens < bl_tokens

def test_llm_adapter():
    from src.config.config import config
    llm = config.get_llm()
    assert llm.model_name == config.model_name

