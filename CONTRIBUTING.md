# Contributing Guide

## Code of Conduct

Be respectful and inclusive to all contributors.

## How to Contribute

### 1. Fork the Repository

```bash
git clone https://github.com/vytrinh116-debug/to-n.git
cd to-n
```

### 2. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes

- Write clean, readable code
- Follow PEP 8 for Python
- Add tests for new features
- Update documentation

### 4. Run Tests

```bash
cd backend
pytest tests/ -v --cov=app
```

### 5. Commit Changes

```bash
git add .
git commit -m "feat: describe your changes"
```

### 6. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 7. Create Pull Request

Create a PR with a clear description of your changes.

## Code Style

### Python

- Use Black for formatting
- Use isort for import sorting
- Follow PEP 8

```bash
black backend/
isort backend/
flake8 backend/
```

### Commit Messages

- Use conventional commits
- Format: `type(scope): description`
- Examples:
  - `feat(api): add error detection endpoint`
  - `fix(ai): improve LLM response parsing`
  - `docs(setup): update installation guide`
  - `test(errors): add logic error detection tests`

## Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Build, CI/CD, dependencies

## Pull Request Process

1. Update README.md with any new features
2. Update docs/ with API changes
3. Ensure tests pass
4. Request review from maintainers
5. Address review comments
6. Squash commits if requested

## Testing Requirements

- Add tests for new features
- Maintain >80% code coverage
- All tests must pass

## Issues

- Check existing issues before creating new ones
- Provide clear descriptions
- Include steps to reproduce for bugs
- Add relevant labels

## Questions?

Open an issue or discussion on GitHub.
