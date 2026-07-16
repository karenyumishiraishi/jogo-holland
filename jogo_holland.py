import streamlit as st

# Configuração da Página
st.set_page_config(page_title="Holland Quest: Sua Jornada", page_icon="🎮")

# Estilização CSS para parecer um jogo de Anime
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #6C63FF; color: white; }
    .question-text { font-size: 24px; font-weight: bold; color: #2E2E2E; margin-bottom: 20px; }
    .profile-card { padding: 20px; border-radius: 15px; background-color: white; border-left: 10px solid #6C63FF; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

# Inicialização do estado do jogo
if 'pergunta_atual' not in st.session_state:
    st.session_state.pergunta_atual = 0
    st.session_state.pontos = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}

# Dados das Perguntas (Baseado em Holland + Anime Culture)
perguntas = [
    {
        "texto": "O Festival Cultural da escola está chegando! Qual equipe você escolhe?",
        "imagem": "https://images.alphacoders.com/610/610425.jpg",
        "opcoes": [
            ("Equipe de Montagem: Adoro montar palcos e mexer com ferramentas.", "R"),
            ("Equipe de Pesquisa: Vou estudar o contexto histórico do nosso tema.", "I"),
            ("Equipe de Design: Vou criar os figurinos e os cartazes artísticos.", "A"),
            ("Equipe de Recepção: Quero garantir que todos os visitantes se sintam bem.", "S"),
            ("Equipe de Marketing: Vou convencer os patrocinadores e liderar as vendas.", "E"),
            ("Equipe de Finanças: Vou cuidar do caixa e organizar o cronograma.", "C"),
        ]
    },
    {
        "texto": "No seu trabalho de meio período, o sistema de computador trava. O que você faz?",
        "imagem": "https://i.pinimg.com/originals/11/65/57/11655745773229f3d9d3326f58a74136.jpg",
        "opcoes": [
            ("Abro o gabinete para ver se há algum cabo solto ou peça superaquecendo.", "R"),
            ("Analiso os logs de erro para entender a lógica por trás da falha.", "I"),
            ("Aproveito para desenhar novas ideias de layout para a loja enquanto espero.", "A"),
            ("Ajudo os clientes que estão esperando, mantendo-os calmos e informados.", "S"),
            ("Tomo a frente e decido como a equipe deve agir sem o sistema.", "E"),
            ("Sigo estritamente o protocolo de emergência escrito no manual.", "C"),
        ]
    },
    # Adicione aqui as outras 13 perguntas seguindo o mesmo padrão...
]

# Função para processar resposta
def responder(sigla):
    st.session_state.pontos[sigla] += 1
    st.session_state.pergunta_atual += 1

# Interface do Jogo
if st.session_state.pergunta_atual < len(perguntas):
    q = perguntas[st.session_state.pergunta_atual]
    
    st.image(q["imagem"], use_container_width=True)
    st.markdown(f"<p class='question-text'>{q['texto']}</p>", unsafe_allow_html=True)
    
    for label, sigla in q["opcoes"]:
        if st.button(label):
            responder(sigla)
            st.rerun()
else:
    # Resultado Final
    st.balloons()
    st.header("🏆 Sua Jornada de Aprendiz foi Concluída!")
    
    # Ordenar perfis
    resultados = sorted(st.session_state.pontos.items(), key=lambda x: x[1], reverse=True)
    top_3 = resultados[:3]
    
    st.subheader("Seu Código de Holland (RIASEC) é:")
    cols = st.columns(3)
    
    perfis_desc = {
        "R": {"nome": "Realista (O Guerreiro)", "desc": "Você é prático e focado em 'mão na massa'. Prefere trabalhar com objetos, máquinas e atividades ao ar livre."},
        "I": {"nome": "Investigativo (O Estrategista)", "desc": "Você é curioso e analítico. Gosta de resolver problemas complexos e buscar o conhecimento."},
        "A": {"nome": "Artístico (O Inovador)", "desc": "Você valoriza a criatividade e a originalidade. Detesta rotinas rígidas e ama se expressar."},
        "S": {"nome": "Social (O Guardião)", "desc": "Seu foco são as pessoas. Você tem vocação para ensinar, curar e ajudar o próximo."},
        "E": {"nome": "Empreendedor (O Comandante)", "desc": "Você é um líder nato. Gosta de influenciar pessoas, bater metas e assumir riscos."},
        "C": {"nome": "Convencional (O Organizador)", "desc": "Você é o mestre da eficiência. Ama organização, dados, regras claras e processos bem feitos."}
    }

    for i, (sigla, pontos) in enumerate(top_3):
        with cols[i]:
            st.markdown(f"### {i+1}º {sigla}")
            st.info(f"**{perfis_desc[sigla]['nome']}**")
            st.write(perfis_desc[sigla]['desc'])

    if st.button("Reiniciar Teste"):
        st.session_state.pergunta_atual = 0
        st.session_state.pontos = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}
        st.rerun()