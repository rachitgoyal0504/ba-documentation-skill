# Contributing

Open an issue describing the business problem, requested behavior, synthetic inputs and expected output. Propose focused changes on a branch; do not include client documents, credentials, personal data or material you lack permission to share. Domain guidance should distinguish discovery prompts from mandatory scope.

Update the corresponding reference, add a scenario with observable expected behavior, and preserve evidence and approval separation. For template changes, check editable fields, formatting, source columns and absence of invented estimates or results. Regenerate the package:
 
```sh
python scripts/validate_skill.py --build
python scripts/validate_skill.py
```

For behavioral tests follow [the evaluation procedure](evaluations/README.md). Record model, environment, input, observed behavior and verdict; do not mark a test passed without execution. Submit a pull request describing changes, validation and limitations.
