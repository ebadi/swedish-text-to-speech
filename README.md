# Quick start

```
docker build -t kblab-tts .
docker run --rm -v $(pwd)/output:/app/output kblab-tts "Wikipedia är en fri encyklopedi, ett uppslagsverk med öppet innehåll. Det innebär att artiklarna i Wikipedia skrivs av människor som du själv, världen över och dygnet runt."
```
