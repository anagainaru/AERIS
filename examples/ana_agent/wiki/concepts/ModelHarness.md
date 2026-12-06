# Model Harness

**Category:** Software Design Pattern  
**Domain:** ML Infrastructure / Apeiron

## Definition
Standardized interface wrapping ML models in Apeiron framework. Provides uniform API for model construction, inference, training, and checkpointing.

## Key Methods
- `update_data_stream()` — connect to live data
- `forward()` — inference
- `training_step()` — single training iteration
- `checkpoint()` — save model state

## Papers Using This
- [[sources/Gainaru-2026-Apeiron]] — Core Apeiron abstraction via BaseModelHarness

## Related Concepts
- [[PyTorchHarness]] — PyTorch-specific implementation
- [[ModelHarnessPattern]] — Design pattern/method

**Status:** Apeiron core abstraction — enables model-agnostic orchestration
