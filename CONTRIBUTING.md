# Guia de Contribuição

Obrigado por considerar contribuir para o FastAPI IA Demo! 🎉

## Como Contribuir

### Reportando Bugs

Se você encontrou um bug, por favor abra uma issue incluindo:

- Descrição clara do problema
- Passos para reproduzir
- Comportamento esperado vs. atual
- Versão do Python e dependências
- Logs de erro (se houver)

### Sugerindo Melhorias

Sugestões são sempre bem-vindas! Abra uma issue com:

- Descrição detalhada da melhoria
- Justificativa (por que seria útil?)
- Exemplos de uso (se aplicável)

### Pull Requests

1. **Fork o projeto**
   ```bash
   git clone https://github.com/seu-usuario/fastapi-ia-demo.git
   ```

2. **Crie uma branch para sua feature**
   ```bash
   git checkout -b feature/MinhaFeature
   ```

3. **Faça suas alterações**
   - Siga o estilo de código existente
   - Adicione comentários quando necessário
   - Atualize a documentação se relevante

4. **Teste suas alterações**
   ```bash
   python test_api.py
   ```

5. **Commit suas mudanças**
   ```bash
   git commit -m "Add: Descrição concisa da feature"
   ```

6. **Push para sua branch**
   ```bash
   git push origin feature/MinhaFeature
   ```

7. **Abra um Pull Request**

## Padrões de Código

### Python

- Siga a PEP 8
- Use type hints sempre que possível
- Docstrings em funções públicas
- Máximo de 100 caracteres por linha

### Commits

Use mensagens de commit claras e descritivas:

- `Add: Nova funcionalidade`
- `Fix: Correção de bug`
- `Update: Atualização de feature existente`
- `Docs: Mudanças na documentação`
- `Refactor: Refatoração de código`

## Estrutura do Código

```
app/
├── main.py          # Aplicação principal
├── config.py        # Configurações
├── models/          # Modelos Pydantic
└── routers/         # Endpoints organizados por domínio
```

## Testando

Antes de enviar um PR, certifique-se de que:

- A API inicia sem erros
- Os endpoints existentes continuam funcionando
- Você testou suas novas funcionalidades
- O código está bem documentado

## Dúvidas?

Abra uma issue ou entre em contato através do LinkedIn.

Obrigado por contribuir! 🚀
