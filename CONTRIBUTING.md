# Contributing to MBA Performance Prediction System

Thank you for your interest in contributing to the MBA Performance Prediction System! This document provides guidelines for contributing to this project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Process](#development-process)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Documentation](#documentation)
- [Submitting Changes](#submitting-changes)

## Code of Conduct

This project follows a code of conduct that ensures a welcoming environment for all contributors. Please be respectful and constructive in all interactions.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- Docker and Docker Compose
- Git
- Basic knowledge of machine learning and web development

### Setting Up Development Environment

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/mba-performance-prediction.git
   cd mba-performance-prediction
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:
   ```bash
   python start.py
   ```

## Development Process

### Branching Strategy

- `main`: Production-ready code
- `develop`: Integration branch for features
- `feature/*`: Feature development branches
- `bugfix/*`: Bug fix branches
- `hotfix/*`: Critical bug fixes

### Creating a New Feature

1. Create a new branch from `develop`:
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/your-feature-name
   ```

2. Make your changes
3. Add tests for your changes
4. Update documentation if needed
5. Submit a pull request

## Coding Standards

### Python Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions small and focused
- Use type hints where appropriate

### Example Code Style

```python
def predict_student_performance(
    math_score: float,
    verbal_score: float,
    duration: int
) -> Dict[str, Any]:
    """
    Predict student performance based on test scores.
    
    Args:
        math_score: Math foundation score (0-100)
        verbal_score: Verbal reasoning score (0-100)
        duration: Test duration in minutes
        
    Returns:
        Dictionary containing prediction results
        
    Raises:
        ValueError: If scores are out of valid range
    """
    if not (0 <= math_score <= 100):
        raise ValueError("Math score must be between 0 and 100")
    
    # Implementation here
    return {"prediction": "High", "confidence": 0.85}
```

### API Design

- Use RESTful principles
- Follow OpenAPI/Swagger standards
- Include proper error handling
- Add input validation
- Provide clear error messages

### Frontend Code

- Use consistent naming conventions
- Add comments for complex logic
- Follow Streamlit best practices
- Ensure responsive design

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov=dashboard

# Run specific test file
pytest tests/test_api.py
```

### Writing Tests

- Write unit tests for all functions
- Include integration tests for API endpoints
- Test error conditions and edge cases
- Aim for 80%+ code coverage

### Example Test

```python
import pytest
from app.main import predict_student_performance

def test_predict_student_performance():
    """Test student performance prediction."""
    result = predict_student_performance(85.0, 78.0, 60)
    
    assert result["prediction"] in ["Low", "Medium", "High", "Very Low"]
    assert 0 <= result["confidence"] <= 1
    assert "timestamp" in result

def test_predict_student_performance_invalid_scores():
    """Test prediction with invalid scores."""
    with pytest.raises(ValueError):
        predict_student_performance(150.0, 78.0, 60)
```

## Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Include type hints
- Document complex algorithms
- Explain business logic

### API Documentation

- Update OpenAPI specifications
- Include example requests/responses
- Document error codes
- Add usage examples

### User Documentation

- Update README files
- Add screenshots for UI changes
- Document new features
- Update deployment guides

## Submitting Changes

### Pull Request Process

1. Ensure all tests pass
2. Update documentation
3. Add your changes to CHANGELOG.md
4. Create a pull request with:
   - Clear description of changes
   - Reference to related issues
   - Screenshots for UI changes
   - Testing instructions

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/updated
```

### Review Process

- All pull requests require review
- Address feedback promptly
- Keep pull requests focused and small
- Respond to comments constructively

## Issue Reporting

### Bug Reports

When reporting bugs, include:
- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Environment details
- Screenshots if applicable

### Feature Requests

For feature requests, include:
- Clear description of the feature
- Use case and benefits
- Implementation suggestions
- Priority level

## Release Process

### Version Numbering

We use semantic versioning (MAJOR.MINOR.PATCH):
- MAJOR: Breaking changes
- MINOR: New features
- PATCH: Bug fixes

### Release Checklist

- [ ] All tests pass
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Version numbers updated
- [ ] Release notes prepared

## Getting Help

- Check existing issues and documentation
- Join our community discussions
- Contact maintainers for urgent issues
- Follow the code of conduct

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation

Thank you for contributing to the MBA Performance Prediction System!
