#!/usr/bin/env python3
"""
Startup verification script to ensure all modules can be imported without errors.
Run this to diagnose import issues before deploying.
"""

import sys
import traceback

print("=" * 60)
print("MediMind Startup Check")
print("=" * 60)

checks = []

# Check 1: Config
print("\n[1] Importing src.config...")
try:
    from src import config
    print("✓ Config imported successfully")
    checks.append(True)
except Exception as e:
    print(f"✗ Config import failed: {e}")
    traceback.print_exc()
    checks.append(False)

# Check 2: Models with lazy loading
print("\n[2] Importing src.models...")
try:
    from src import models
    print("✓ Models imported successfully")
    print(f"  - Model path: {models.MODEL_PATH}")
    print(f"  - Model loaded: {models.pipe_lr is not None} (should be False for lazy load)")
    checks.append(True)
except Exception as e:
    print(f"✗ Models import failed: {e}")
    traceback.print_exc()
    checks.append(False)

# Check 3: Utils
print("\n[3] Importing src.utils...")
try:
    from src import utils
    print("✓ Utils imported successfully")
    checks.append(True)
except Exception as e:
    print(f"✗ Utils import failed: {e}")
    traceback.print_exc()
    checks.append(False)

# Check 4: Analysis
print("\n[4] Importing src.analysis...")
try:
    from src import analysis
    print("✓ Analysis imported successfully")
    print(f"  - Together client: {analysis.together_client is not None}")
    print(f"  - OpenAI client: {analysis.openai_client is not None}")
    checks.append(True)
except Exception as e:
    print(f"✗ Analysis import failed: {e}")
    traceback.print_exc()
    checks.append(False)

# Check 5: UI
print("\n[5] Importing src.ui...")
try:
    from src import ui
    print("✓ UI imported successfully")
    checks.append(True)
except Exception as e:
    print(f"✗ UI import failed: {e}")
    traceback.print_exc()
    checks.append(False)

# Summary
print("\n" + "=" * 60)
print(f"Results: {sum(checks)}/{len(checks)} checks passed")
if all(checks):
    print("✓ All startup checks passed! App should start.")
    sys.exit(0)
else:
    print("✗ Some checks failed. See errors above.")
    sys.exit(1)
