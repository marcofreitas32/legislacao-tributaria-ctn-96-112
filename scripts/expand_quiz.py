# -*- coding: utf-8 -*-
"""Mescla questões extras em data/quiz.json (executar uma vez)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data" / "quiz.json"

EXTRA = [
  # cap1 — fontes
  ("cap1", "Norma complementar (art. 100) difere de lei complementar (CF art. 146) porque:", ["A primeira é aprovada pelo Congresso", "A segunda é ato infralegal da Receita", "A primeira é ato infralegal; a segunda é espécie legislativa", "São sinônimos", "Ambas criam tributos"], 2, "Art. 100 ≠ Lei Complementar."),
  ("cap1", "Quanto ao art. 97, § 2º CTN, atualizar monetariamente a base até o índice oficial:", ["É majoração e exige lei", "Não é majoração", "Exige MP", "Veda decreto sempre", "Só para IPTU"], 1, "§ 2º — não é majoração."),
  ("cap1", "Tratado internacional aprovado conforme CF pode, segundo STF:", ["Nunca isentar ICMS", "Isentar tributo municipal/estadual (Chefe de Estado)", "Revogar CF", "Criar tributo por decreto", "Dispensar lei ordinária sempre"], 1, "República Federativa como soberania."),
  ("cap1", "Decreto regulamentar tributário (art. 99) NÃO pode:", ["Detalhar obrigação acessória", "Atualizar BC monetariamente nos limites legais", "Ir além do conteúdo da lei que regulamenta", "Organizar formulários", "Regulamentar prazos procedimentais"], 2, "Conteúdo e alcance restritos à lei-mãe."),
  ("cap1", "Convênio CONFAZ (art. 100, IV) integra:", ["Somente direito penal", "Legislação tributária como norma complementar", "Apenas CLT", "CF apenas", "Jurisprudência"], 1, "Inciso IV do art. 100."),
  ("cap1", "Mitigação: alíquotas de II, IE, IPI e IOF podem ser alteradas pelo Executivo:", ["Sem lei alguma", "Nos limites da lei (CF art. 153, § 1º)", "Por portaria isolada sem lei", "Por IN da RFB", "Por decisão judicial"], 1, "CF autoriza dentro dos limites legais."),
  ("cap1", "Obrigação acessória (art. 113, § 2º) decorre da:", ["Somente lei ordinária isolada", "Legislação tributária", "Apenas súmula", "Somente tratado sem lei", "Apenas EC"], 1, "Decora da legislação tributária ampla."),
  ("cap1", "Prática reiterada do Fisco (art. 100, III) é exemplo de:", ["Integração art. 108", "Norma complementar", "Lei ordinária", "Jurisprudência vinculante automática", "Costume civil"], 1, "Costume administrativo, não art. 108."),
  ("cap1", "Somente a lei pode cominar penalidades (art. 97, V). Logo, IN que cria multa nova é:", ["Válida se técnica", "Inválida — usurpa reserva legal", "Válida se publicada", "Válida para COFINS", "Válida com consulta"], 1, "Penalidade exige lei."),
  ("cap1", "Modificar base de cálculo tornando tributo mais oneroso (art. 97, § 1º):", ["Não precisa de lei", "Equipara-se a majoração", "É atualização monetária", "É detalhamento acessório", "É convênio"], 1, "§ 1º equipara a majoração."),
  ("cap1", "Art. 96 abrange norma que verse sobre tributos:", ["Somente integralmente", "No todo ou em parte", "Somente se for lei exclusiva", "Nunca decreto", "Nunca tratado"], 1, "No todo ou em parte."),
  ("cap1", "Decisão administrativa com eficácia normativa exige:", ["Apenas boa-fé", "Lei atribuindo eficácia normativa", "Súmula STF", "MP", "Ato único sem lei"], 1, "Art. 100, II + lei."),
  # cap2
  ("cap2", "Vigência de convênio (art. 103, III) inicia:", ["Na publicação sempre", "Na data neles prevista", "Em 30 dias", "No exercício seguinte", "Em 45 dias LINDB"], 1, "Data prevista no convênio."),
  ("cap2", "Art. 101 CTN remete vigência às normas jurídicas em geral, incluindo:", ["Só CTN", "LINDB e técnica legislativa", "Só MP", "Só EC", "Só tratados"], 1, "LINDB/LC 95."),
  ("cap2", "Anterioridade anual para impostos sobre patrimônio/renda (art. 104 + CF 150, III, b):", ["Vigência imediata", "1º dia do exercício seguinte", "45 dias", "3 meses", "Na publicação"], 1, "Regra do exercício seguinte."),
  ("cap2", "Anterioridade nonagesimal (CF art. 150, III, c) exige:", ["Mínimo 45 dias", "Mínimo 90 dias", "Mínimo 30 dias", "Nenhum prazo", "180 dias"], 1, "Nonagesimal = 90 dias."),
  ("cap2", "Norma complementar tipo ato administrativo (art. 103, I) vigora:", ["Em 30 dias", "Na publicação", "No exercício seguinte", "Após consulta", "Na data do convênio"], 1, "Salvo disposição em contrário."),
  ("cap2", "Extraterritorialidade (art. 102): município tributa fora do território se:", ["Sempre", "Por decreto isolado", "Houver convênio ou normas gerais da União", "Por analogia", "Por equidade"], 2, "Convênio ou normas gerais."),
  ("cap2", "Revogação de isenção fiscal segue, no CTN (art. 104, III):", ["Efeito imediato", "1º dia do exercício seguinte (art. 178)", "45 dias", "3 meses", "Na publicação"], 1, "Observado art. 178."),
  ("cap2", "LC 95/1998 (citada com art. 101) trata de:", ["Só penalidades", "Elaboração e técnica de vigência das leis", "Só isenção", "Só ICMS", "Só consultas"], 1, "Técnica legislativa."),
  ("cap2", "Antecipação de prazo de recolhimento:", ["É majoração — SV 50 diz que não", "Sempre exige EC", "Proibida", "Exige LC", "Só para IPTU"], 0, "SV 50/STF — não é majoração."),
  ("cap2", "Decisão com eficácia normativa (art. 103, II) vigora após:", ["Publicação imediata", "30 dias da publicação", "45 dias", "Exercício seguinte", "90 dias da CF"], 1, "30 dias após publicação."),
  ("cap2", "Repristinação automática na vigência tributária (regra geral):", ["Sempre ocorre", "Não — salvo disposição expressa (LINDB)", "Ocorre para MP", "Ocorre para decreto", "Ocorre para convênio"], 1, "LINDB — sem repristinação automática."),
  ("cap2", "Art. 104 conecta-se com CF art. 150, § 1º para:", ["Imunidades", "Instituição de impostos em começo de vigência no exercício", "Só taxas", "Só contribuições", "Só ITR"], 1, "Início de vigência escalonado."),
  # cap3
  ("cap3", "Art. 105 aplica legislação tributária a fatos geradores:", ["Só pretéritos", "Futuros e pendentes", "Só encerrados", "Só após 45 dias", "Só com MP"], 1, "Caput art. 105."),
  ("cap3", "Fato gerador pendente relaciona-se com art. 116 quanto a:", ["Imunidade", "Momento de conclusão do fato sob lei vigente", "Só multa", "Só taxa", "Consulta"], 1, "Art. 116 + 105."),
  ("cap3", "Lei interpretativa (art. 106, I) não pode:", ["Retroagir", "Aplicar penalidade retroativa sobre o passado interpretado", "Aplicar a fatos futuros", "Ser publicada", "Ser revogada"], 1, "Excluída penalidade retroativa."),
  ("cap3", "Retroatividade benéfica (art. 106, II) exige, entre outros:", ["Ato definitivamente julgado sempre", "Ato não definitivamente julgado", "Só MP", "Fraude comprovada", "Maior alíquota"], 1, "Não definitivamente julgado."),
  ("cap3", "Alínea b do art. 106, II exige ausência de:", ["Lei", "Fraude e falta de pagamento de tributo", "Contribuinte", "Consulta", "Decreto"], 1, "Não fraudulento + sem falta de pagamento."),
  ("cap3", "Súmula 584/STF (IR anual) foi:", ["Reforçada", "Superada (RE 183.130 / Tema 168)", "Aplicada ao ICMS", "Convertida em lei", "Revogada pelo CTN"], 1, "Superação jurisprudencial."),
  ("cap3", "Art. 106, II, b em regra NÃO alcança:", ["Multas punitivas em hipóteses específicas da lei", "Alteração livre de alíquota sem lei", "Ato não definitivo", "Lei interpretativa", "Consulta"], 1, "FGV: não retroage alíquota amplamente."),
  ("cap3", "Aplicação imediata (art. 105) significa:", ["Esperar exercício seguinte", "Aplicar-se a fatos futuros e pendentes ao entrar em vigor", "Só após 90 dias", "Só com consulta", "Só pretérito"], 1, "Imediatidade para futuros/pendentes."),
  ("cap3", "Lei nova sobre obrigação acessória pendente, em regra:", ["Nunca aplica", "Pode aplicar conforme 105 e natureza do fato", "Só com EC", "Só com tratado", "Só com equidade"], 1, "Análise com 105/116."),
  ("cap3", "Art. 106 inciso I aplica-se a:", ["Somente penalidades", "Lei expressamente interpretativa", "Somente isenção", "Só convênio", "Só decreto"], 1, "Inciso I específico."),
  ("cap3", "Processo administrativo com decisão não transitada pode ser afetado por:", ["Só integração", "Retroatividade benéfica do art. 106, II", "Só STF sempre", "Só LC 95", "Imunidade"], 1, "Não definitivamente julgado."),
  ("cap3", "Irretroatividade geral deriva da segurança jurídica, mas CTN admite exceções nos arts.:", ["97 e 98", "105 e 110", "106 e casos legais", "201 e 202", "150 e 151"], 2, "Art. 106 exceções."),
  # cap4
  ("cap4", "Interpretação x integração: lacuna na lei resolve-se pelo art.:", ["111", "112", "108", "97", "100"], 2, "108 integra; 107-112 interpretam."),
  ("cap4", "Art. 109: efeitos tributários de institutos de direito privado:", ["Vêm do direito privado", "Definem-se pelo direito tributário", "Vêm da equidade", "Vêm do costume", "Vêm do STJ sempre"], 1, "Não se usa privado para efeitos tributários."),
  ("cap4", "Art. 110 veda alterar conceito de direito privado usado pela CF para:", ["Multas", "Definir ou limitar competência tributária", "Consultas", "Prazos", "Decretos"], 1, "Proteção da competência constitucional."),
  ("cap4", "Art. 111 alcança dispensa de obrigação:", ["Principal", "Acessória", "Penal somente", "Tributo sempre", "Nenhuma"], 1, "Inciso III — acessória."),
  ("cap4", "Extinção do crédito tributário no art. 111:", ["Está expressa", "Está por analogia", "Não está — pegadinha FGV", "Está no inciso II", "Está no inciso I"], 2, "Só suspensão/exclusão, não extinção."),
  ("cap4", "Imunidade constitucional e art. 111:", ["Aplicam literal", "Imunidade não entra no 111 — interpretação teleológica STF", "São idênticas", "Vedadas", "Só municipal"], 1, "Imunidade fora do 111."),
  ("cap4", "Art. 112 aplica-se quando há dúvida em lei sobre:", ["Alíquota", "Isenção ampla", "Infrações e penalidades", "Convênio", "Vigência"], 2, "Somente sanções com dúvida."),
  ("cap4", "LC 236/2026 no art. 107, § 3º — consulta:", ["Vincula qualquer contribuinte", "Efeitos ao consulente; interpretação vincula órgão emissor", "Dispensa tributo", "Revoga lei", "Substitui STF"], 1, "Efeito subjetivo + vinculação interna."),
  ("cap4", "Art. 107, § 2º (LC 236): vinculação da solução/parecer:", ["Universal", "Restrita ao órgão emissor", "Só ao STF", "Ao contribuinte e terceiros", "Ao Judiciário"], 1, "Âmbito do órgão emissor."),
  ("cap4", "SV 31 (ISS) relaciona-se com art.:", ["96", "110", "100", "104", "201"], 1, "Conceito de serviço e competência."),
  ("cap4", "Interpretação literal de isenção (art. 111):", ["Permite extensão por analogia", "Veda extensão além da letra", "Usa equidade primeiro", "Ignora texto", "Usa costume"], 1, "Literal = estrita benefício."),
  ("cap4", "In dubio pro acusado (art. 112) pressupõe:", ["Dúvida real na lei sancionadora", "Qualquer dúvida tributária", "Dúvida na alíquota", "Dúvida na vigência", "Dúvida na consulta"], 0, "Dúvida na lei de infração/penalidade."),
  # cap5
  ("cap5", "Ordem do art. 108 CTN (caput):", ["Facultativa", "Sucessiva e vinculada", "Só equidade", "Só costume", "LINDB idêntica"], 1, "Sucessivamente na ordem indicada."),
  ("cap5", "Art. 108, § 1º — analogia tributária:", ["Pode criar tributo sem lei", "Vedada para exigir tributo não previsto em lei", "Permite isenção ampla", "Dispensa lei", "Substitui CF"], 1, "Vedada analogia para instituir/exigir tributo."),
  ("cap5", "Art. 108, § 2º — equidade:", ["Dispensa tributo devido", "Não dispensa tributo devido", "Cria tributo", "Revoga art. 97", "Substitui consulta"], 1, "Equidade não dispensa tributo."),
  ("cap5", "Costumes no art. 108:", ["São segundo método", "Não constam — diferente da LINDB", "São prioritários", "Dispensam lei", "Igual art. 4º LINDB"], 1, "CTN não traz costumes no 108."),
  ("cap5", "Práticas reiteradas (art. 100, III) x art. 108:", ["São a mesma coisa", "Práticas são norma complementar, não integração por 108", "Ambos dispensam tributo", "Ambos criam tributo", "Vedadas"], 1, "Distinção FGV clássica."),
  ("cap5", "Integração: após analogia, segue:", ["Equidade direto", "Princípios gerais de direito tributário", "Costume", "MP", "Súmula"], 1, "Inciso II art. 108."),
  ("cap5", "Art. 4º LINDB x art. 108: LINDB traz:", ["Analogia e equidade apenas", "Analogia, costumes e princípios gerais", "Só práticas administrativas", "Só consultas", "Idênticos"], 1, "LINDB inclui costumes; CTN não no 108."),
  ("cap5", "Pular analogia e ir à equidade:", ["Regular se Fisco preferir", "Irregular — viola ordem do caput", "Obrigatório", "Só para contribuinte", "Permitido em taxas"], 1, "Ordem sucessiva obrigatória."),
  ("cap5", "Princípios gerais de direito público no art. 108 são inciso:", ["I", "II", "III", "IV", "V"], 2, "Terceiro degrau A-T-P-E."),
  ("cap5", "Lacuna procedural sem norma expressa integra-se, em regra, pelo:", ["Art. 112", "Art. 108", "Art. 111", "Art. 97", "Só CF"], 1, "Lacuna → integração."),
  ("cap5", "Analogia tributária (art. 108, § 1º) comparada à penal:", ["Idêntica", "No tributário veda exigir tributo sem lei; na penal pode haver analogia in malam partem com ressalvas", "Vedada sempre", "Dispensa texto legal", "Só STF decide"], 1, "Vedação específica no tributário."),
  ("cap5", "Equidade (art. 108, IV) situa-se:", ["Antes da analogia", "Após esgotar analogia e princípios I e III", "No lugar da lei", "Só no penal", "Na LINDB apenas"], 1, "Último degrau do rol."),
]

def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    next_id = max(q["id"] for q in data["questions"]) + 1
    for chapter, question, options, correct, explanation in EXTRA:
        data["questions"].append({
            "id": next_id,
            "chapter": chapter,
            "question": question,
            "options": options,
            "correctIndex": correct,
            "explanation": explanation,
        })
        next_id += 1
    data["meta"]["questionsPerRound"] = 6
    data["meta"]["poolSize"] = len(data["questions"])
    PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Total questions:", len(data["questions"]))


if __name__ == "__main__":
    main()