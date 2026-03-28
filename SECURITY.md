### 3. The `SECURITY.md` file

**What it is:** A standard document that tells people how to handle security issues if they find a bug in your code, and sets rules for what _not_ to do.
**Why you need it:** It shows you take data protection seriously and provides a safe way for people to contact you instead of posting your vulnerabilities publicly.

Create a file named **`SECURITY.md`** and paste this in:

```markdown
# Security Policy

## Supported Versions

Currently, only the `main` branch of this repository is actively supported with security updates.

## Reporting a Vulnerability

If you discover a security vulnerability within this project, please **do not** create a public GitHub issue.

Instead, please send a private message or email to the repository owner. We take all security vulnerabilities seriously and will work to patch them immediately.

## API Keys & Credentials

**Never commit sensitive information to this repository.** If you are forking or downloading this project, ensure that your Google Gemini API key and MySQL database credentials remain strictly in your local `.streamlit/secrets.toml` or `.env` file. These files are explicitly ignored in the `.gitignore` configuration.
```
