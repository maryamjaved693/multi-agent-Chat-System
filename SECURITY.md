# Security Guide

## API Key Management

**IMPORTANT**: Never commit API keys or secrets to version control!

### Current Status

The hardcoded Groq API key has been removed from the codebase. You now need to:

1. **Set the API key as an environment variable**:
   ```bash
   export GROQ_API_KEY="your-groq-api-key-here"
   ```

2. **Or create a `.env` file** (already in `.gitignore`):
   ```bash
   echo "GROQ_API_KEY=your-groq-api-key-here" > .env
   ```

### Removing Secrets from Git History

If you've already committed a secret to git, you need to remove it from the history:

#### Option 1: Using git-filter-repo (Recommended)

```bash
# Install git-filter-repo if not already installed
pip install git-filter-repo

# Remove the secret from all commits
git filter-repo --path app.py --path docker-compose.yml --invert-paths --force

# Or remove specific strings

```

#### Option 2: Using BFG Repo-Cleaner

```bash
# Download BFG from https://rtyley.github.io/bfg-repo-cleaner/

# Create a file with secrets to remove

# Clean the repository
java -jar bfg.jar --replace-text secrets.txt

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

#### Option 3: Manual Git History Rewrite

```bash
# Interactive rebase to edit commits
git rebase -i HEAD~5  # Adjust number based on how many commits back

# In the editor, change 'pick' to 'edit' for commits with secrets
# Then for each commit:
git commit --amend  # Remove the secret
git rebase --continue
```

### After Removing Secrets

1. **Force push** (⚠️ This rewrites history):
   ```bash
   git push --force origin main
   ```

2. **Notify collaborators** to re-clone the repository:
   ```bash
   # They should:
   git fetch origin
   git reset --hard origin/main
   ```

3. **Rotate the exposed API key**:
   - Go to [Groq Console](https://console.groq.com/)
   - Revoke the old API key
   - Generate a new one
   - Update your environment variables

### Best Practices

1. ✅ Always use environment variables for secrets
2. ✅ Add `.env` files to `.gitignore`
3. ✅ Use `.env.example` as a template (without real values)
4. ✅ Never commit secrets, even in old commits
5. ✅ Rotate keys if accidentally exposed
6. ✅ Use secret management tools in production (AWS Secrets Manager, HashiCorp Vault, etc.)

### Verification

Check that no secrets are in your current code:
```bash
# Search for potential secrets
grep -r "gsk_" . --exclude-dir=venv --exclude-dir=.git
```

If nothing is found, you're good to go!

