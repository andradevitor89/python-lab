"""Unified example usage for Yelum and HDI dataclasses.

This module demonstrates how to use the YelumRequest and HdiRequest dataclasses
for loading and processing insurance request data from JSON files.
"""

import json

from yelum_dataclasses import YelumRequest
from hdi_dataclasses import HdiRequest


# Constants
YELUM_JSON_FILE = 'yelum_request.json'
HDI_JSON_FILE = 'hdi_request.json'


def load_yelum_request_from_json(json_file_path: str) -> YelumRequest:
    """Load a YelumRequest object from a JSON file.
    
    Args:
        json_file_path: Path to the JSON file
        
    Returns:
        YelumRequest dataclass instance
        
    Raises:
        FileNotFoundError: If the JSON file is not found
        json.JSONDecodeError: If the JSON file is invalid
        ValueError: If data validation fails
    """
    return YelumRequest.from_json_file(json_file_path)


def load_hdi_request_from_json(json_file_path: str) -> HdiRequest:
    """Load a HdiRequest object from a JSON file.
    
    Args:
        json_file_path: Path to the JSON file
        
    Returns:
        HdiRequest dataclass instance
        
    Raises:
        FileNotFoundError: If the JSON file is not found
        json.JSONDecodeError: If the JSON file is invalid
        ValueError: If data validation fails
    """
    return HdiRequest.from_json_file(json_file_path)


def demonstrate_yelum_usage() -> None:
    """Demonstrate YelumRequest dataclasses usage.
    
    Loads and displays YelumRequest data from JSON file, showing various
    fields and nested structures. This is a read-only demonstration.
    """
    try:
        # Load the JSON data into a YelumRequest object
        print("=" * 80)
        print("DEMONSTRAÇÃO YELUM REQUEST")
        print("=" * 80)
        print("Carregando YelumRequest do JSON...")
        yelum_request = load_yelum_request_from_json(YELUM_JSON_FILE)
        
        print("\n" + "=" * 60)
        print("DADOS PRINCIPAIS")
        print("=" * 60)
        print(f"Centro de Lucro: {yelum_request.CentroLucroOcorrencia}")
        print(f"Valor do Prêmio: {yelum_request.ValorPremioDevido}")
        print(f"Número da Ocorrência: {yelum_request.NumeroOcorrencia}")
        print(f"Data de Emissão: {yelum_request.DataEmissao}")
        print(f"Data de Proposta: {yelum_request.DataProposta}")
        print(f"Quantidade de Parcelas: {yelum_request.QuantidadeParcelas}")
        
        print("\n" + "=" * 60)
        print("VEÍCULO SEGURADO")
        print("=" * 60)
        print(f"Marca: {yelum_request.VeiculoSegurado.Marca}")
        print(f"Modelo: {yelum_request.VeiculoSegurado.DescricaoModelo}")
        print(f"Ano de Fabricação: {yelum_request.VeiculoSegurado.AnoFabricacao}")
        print(f"Ano do Modelo: {yelum_request.VeiculoSegurado.AnoModelo}")
        print(f"Combustível: {yelum_request.VeiculoSegurado.Combustivel}")
        print(f"Cambio: {yelum_request.VeiculoSegurado.Cambio}")
        print(f"Valor FIPE: {yelum_request.VeiculoSegurado.ValorVeiculoFipe}")
        print(f"Cavalos do Motor: {yelum_request.VeiculoSegurado.CavalosMotor}")
        print(f"Cilindrada: {yelum_request.VeiculoSegurado.CilindradaMotor}")
        print(f"Quantidade de Passageiros: {yelum_request.VeiculoSegurado.QuantidadePassageiros}")
        print(f"Quantidade de Portas: {yelum_request.VeiculoSegurado.QuantidadePortas}")
        
        print("\n" + "=" * 60)
        print("CONDUTOR")
        print("=" * 60)
        print(f"Nome Principal: {yelum_request.Condutor.NomePrincipalApolice}")
        print(f"Nome no Sinistro: {yelum_request.Condutor.NomeSinistro}")
        print(f"Data de Nascimento: {yelum_request.Condutor.DataNascimento}")
        print(f"Sexo: {yelum_request.Condutor.Sexo}")
        print(f"Estado Civil: {yelum_request.Condutor.EstadoCivil}")
        print(f"É Segurado: {yelum_request.Condutor.IndicadorSegurado}")
        print(f"Tipo: {yelum_request.Condutor.Tipo}")
        
        print("\n" + "=" * 60)
        print("COBERTURAS")
        print("=" * 60)
        print(f"Quantidade de Coberturas: {len(yelum_request.Coberturas)}")
        for i, cobertura in enumerate(yelum_request.Coberturas, 1):
            print(f"  Cobertura {i}:")
            print(f"    Código: {cobertura.CodigoCobertura}")
            print(f"    Valor: {cobertura.ValorCobertura}")
            print(f"    Verba: {cobertura.CodigoVerba}")
        
        print("\n" + "=" * 60)
        print("AVARIAS SEGURADO")
        print("=" * 60)
        print(f"Quantidade de Avarias: {len(yelum_request.AvariasSegurado)}")
        for i, avaria in enumerate(yelum_request.AvariasSegurado, 1):
            print(f"  Avaria {i}:")
            print(f"    Código da Avaria: {avaria.CodigoAvaria}")
            print(f"    Código do Local: {avaria.CodigoLocal}")
        
        print("\n" + "=" * 60)
        print("AVISO SEGURADO")
        print("=" * 60)
        print(f"Canal de Abertura: {yelum_request.AvisoSegurado.CanalAbertura}")
        print(f"Código do Evento: {yelum_request.AvisoSegurado.CodigoEvento}")
        print(f"Data de Abertura: {yelum_request.AvisoSegurado.DataAberturaAviso}")
        print(f"Data da Ocorrência: {yelum_request.AvisoSegurado.DataOcorrencia}")
        print(f"Descrição: {yelum_request.AvisoSegurado.DescricaoOcorrencia}")
        print(f"Local: {yelum_request.AvisoSegurado.DescricaoLocalOcorrencia}")
        print(f"UF: {yelum_request.AvisoSegurado.UfOcorrencia}")
        print(f"Cidade: {yelum_request.AvisoSegurado.NomeCidadeOcorrencia}")
        print(f"Bairro: {yelum_request.AvisoSegurado.NomeBairroOcorrencia}")
        
        print("\n" + "=" * 60)
        print("APÓLICE")
        print("=" * 60)
        print(f"Código do Ramo: {yelum_request.Apolice.CodigoRamoContrato}")
        print(f"Data Fim Vigência: {yelum_request.Apolice.DataFimVigencia}")
        print(f"Data Primeira Emissão: {yelum_request.Apolice.DataPrimeiraEmissao}")
        print(f"Valor Total IS: {yelum_request.Apolice.Coberturas.ValorTotalIS}")
        print(f"RCF Danos Materiais: {yelum_request.Apolice.Coberturas.RcfDanosMateriais['ValorIS']}")
        
        print("\n" + "=" * 60)
        print("LOCALIZAÇÃO")
        print("=" * 60)
        print(f"Latitude Ocorrência: {yelum_request.LatitudeOcorrencia}")
        print(f"Longitude Ocorrência: {yelum_request.LongitudeOcorrencia}")
        print(f"Latitude Risco: {yelum_request.LatitudeRisco}")
        print(f"Longitude Risco: {yelum_request.LongitudeRisco}")
        print(f"CEP Risco: {yelum_request.CepRisco}")
        print(f"Distância Ocorrência-CEP Risco: {yelum_request.DistanciaOcorrenciaCepRisco}")
        
        print("\n" + "=" * 60)
        print("EXEMPLO YELUM CONCLUÍDO COM SUCESSO!")
        print("=" * 60)
        
    except FileNotFoundError:
        print(f"Erro: Arquivo {YELUM_JSON_FILE} não encontrado!")
    except json.JSONDecodeError as e:
        print(f"Erro ao fazer parse do JSON: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")


def demonstrate_hdi_usage() -> None:
    """Demonstrate HdiRequest dataclasses usage.
    
    Loads and displays HdiRequest data from JSON file, showing various
    fields and nested structures. This is a read-only demonstration.
    """
    try:
        # Load the JSON data into a HdiRequest object
        print("\n" + "=" * 80)
        print("DEMONSTRAÇÃO HDI REQUEST")
        print("=" * 80)
        print("Carregando HdiRequest do JSON...")
        hdi_request = load_hdi_request_from_json(HDI_JSON_FILE)
        
        print("\n" + "=" * 60)
        print("DADOS PRINCIPAIS")
        print("=" * 60)
        print(f"Data Início Vigência Apólice: {hdi_request.DataInicioVigenciaApolice}")
        print(f"Data Nascimento Segurado: {hdi_request.DataNascimentoSegurado}")
        print(f"Indicador Elegível Vistoria Domicílio: {hdi_request.IndicadorElegivelVistoriaDomicilio}")
        print(f"Indicador Elegível Referenciada: {hdi_request.IndicadorElegivelReferenciada}")
        print(f"Indicador Elegível Fornecimento: {hdi_request.IndicadorElegivelFornecimento}")
        print(f"ID Tipo Liquidação: {hdi_request.IDTipoLiquidacao}")
        print(f"Segurado Assume Culpa: {hdi_request.SeguradoAssumeCulpa}")
        print(f"Tipo Renovação: {hdi_request.TipoRenovacao}")
        print(f"Valor Franquia Segurado: {hdi_request.ValorFranquiaSegurado}")
        print(f"Indicador Terceiros Envolvidos: {hdi_request.IndicadorTerceirosEnvolvidos}")
        
        print("\n" + "=" * 60)
        print("VEÍCULO SEGURADO")
        print("=" * 60)
        print(f"Marca: {hdi_request.VeiculoSegurado.Marca}")
        print(f"Modelo: {hdi_request.VeiculoSegurado.DescricaoModelo}")
        print(f"Ano de Fabricação: {hdi_request.VeiculoSegurado.AnoFabricacao}")
        print(f"Ano do Modelo: {hdi_request.VeiculoSegurado.AnoModelo}")
        print(f"Configuração: {hdi_request.VeiculoSegurado.Configuracao}")
        print(f"Importação: {hdi_request.VeiculoSegurado.Importacao}")
        print(f"Porte: {hdi_request.VeiculoSegurado.Porte}")
        print(f"Valor FIPE: {hdi_request.VeiculoSegurado.ValorVeiculoFipe}")
        print(f"Categoria Tarifária: {hdi_request.VeiculoSegurado.DescricaoCategoriaTarifaria}")
        print(f"Chassi: {hdi_request.VeiculoSegurado.Chassi}")
        print(f"Placa: {hdi_request.VeiculoSegurado.Placa}")
        print(f"Possui Vistoria Pendente: {hdi_request.VeiculoSegurado.PossuiVistoriaPendente}")
        print(f"Indicador Lista Restritiva: {hdi_request.VeiculoSegurado.IndicadorListaRestritiva}")
        print(f"Indicador Leilão: {hdi_request.VeiculoSegurado.IndicadorLeilao}")
        print(f"Indicador Moto: {hdi_request.VeiculoSegurado.IndicadorMoto}")
        print(f"Quantidade Sinistros RNS: {hdi_request.VeiculoSegurado.QuantidadeSinistrosRNS}")
        
        print("\n" + "=" * 60)
        print("LAUDO SEGURADO")
        print("=" * 60)
        print(f"ID Versão Laudo: {hdi_request.VeiculoSegurado.LaudoSegurado.IdVersaoLaudo}")
        print(f"Valor Bruto Custo Laudo: {hdi_request.VeiculoSegurado.LaudoSegurado.ValorBrutoCustoLaudo}")
        print(f"Valor Custo Oficina: {hdi_request.VeiculoSegurado.LaudoSegurado.ValorCustoOficina}")
        print(f"Valor Custo Peça: {hdi_request.VeiculoSegurado.LaudoSegurado.ValorCustoPeca}")
        print(f"Valor Líquido Custo Laudo: {hdi_request.VeiculoSegurado.LaudoSegurado.ValorLiqCustoLaudo}")
        
        print("\n" + "=" * 60)
        print("VEÍCULO TERCEIRO")
        print("=" * 60)
        print(f"Ano de Fabricação: {hdi_request.VeiculoTerceiro.AnoFabricacao}")
        print(f"Ano do Modelo: {hdi_request.VeiculoTerceiro.AnoModelo}")
        print(f"Configuração: {hdi_request.VeiculoTerceiro.Configuracao}")
        print(f"Importação: {hdi_request.VeiculoTerceiro.Importacao}")
        print(f"Marca: {hdi_request.VeiculoTerceiro.Marca}")
        print(f"Porte: {hdi_request.VeiculoTerceiro.Porte}")
        print(f"Valor FIPE: {hdi_request.VeiculoTerceiro.ValorVeiculoFipe}")
        print(f"Modelo: {hdi_request.VeiculoTerceiro.DescricaoModelo}")
        print(f"Placa: {hdi_request.VeiculoTerceiro.Placa}")
        print(f"Chassi: {hdi_request.VeiculoTerceiro.Chassi}")
        print(f"Categoria Tarifária: {hdi_request.VeiculoTerceiro.DescricaoCategoriaTarifaria}")
        
        print("\n" + "=" * 60)
        print("AVISO SEGURADO")
        print("=" * 60)
        print(f"Canal de Abertura: {hdi_request.AvisoSegurado.CanalAbertura}")
        print(f"Código do Evento: {hdi_request.AvisoSegurado.CodigoEvento}")
        print(f"Código Complemento Causa: {hdi_request.AvisoSegurado.CodigoComplentoCausa}")
        print(f"Código Tipo Pessoa Reclamante: {hdi_request.AvisoSegurado.CodigoTipoPessoaReclamante}")
        print(f"Data de Abertura: {hdi_request.AvisoSegurado.DataAberturaAviso}")
        print(f"Data da Ocorrência: {hdi_request.AvisoSegurado.DataOcorrencia}")
        print(f"Descrição: {hdi_request.AvisoSegurado.DescricaoOcorrencia}")
        print(f"Telefone Segurado: {hdi_request.AvisoSegurado.TelefoneSegurado}")
        print(f"Celular Segurado: {hdi_request.AvisoSegurado.CelularSegurado}")
        print(f"Celular SMS: {hdi_request.AvisoSegurado.CelularSMS}")
        print(f"Email Segurado: {hdi_request.AvisoSegurado.EmailSegurado}")
        print(f"CPF/CNPJ Segurado: {hdi_request.AvisoSegurado.CPFCNPJSegurado}")
        print(f"Quantidade Total Terceiros Envolvidos: {hdi_request.AvisoSegurado.QuantidadeTotalTerceirosEnvolvidos}")
        
        print("\n" + "=" * 60)
        print("AVISO TERCEIRO")
        print("=" * 60)
        print(f"Canal de Abertura: {hdi_request.AvisoTerceiro.CanalAbertura}")
        print(f"Código do Evento: {hdi_request.AvisoTerceiro.CodigoEvento}")
        print(f"Código Complemento Causa: {hdi_request.AvisoTerceiro.CodigoComplentoCausa}")
        print(f"Telefone Terceiro: {hdi_request.AvisoTerceiro.TelefoneTerceiro}")
        print(f"Celular Terceiro: {hdi_request.AvisoTerceiro.CelularTerceiro}")
        print(f"Email Terceiro: {hdi_request.AvisoTerceiro.EmailTerceiro}")
        print(f"CPF/CNPJ Terceiro: {hdi_request.AvisoTerceiro.CPFCNPJTerceiro}")
        print(f"Endereço Terceiro: {hdi_request.AvisoTerceiro.EnderecoTerceiro}")
        
        print("\n" + "=" * 60)
        print("OFICINA SEGURADO")
        print("=" * 60)
        print(f"Código: {hdi_request.OficinaSegurado.Codigo}")
        print(f"Tipo de Oficina: {hdi_request.OficinaSegurado.TipoOficina}")
        print(f"Valor: {hdi_request.OficinaSegurado.Valor}")
        print(f"Valor Líquido Estimativa Complementar: {hdi_request.OficinaSegurado.ValorLiquidoEstimativaComplementar}")
        print(f"Valor Líquido Estimativa Fornecimento Peças: {hdi_request.OficinaSegurado.ValorLiquidoEstimativaFornecimentoPecas}")
        
        print("\n" + "=" * 60)
        print("OFICINA TERCEIRO")
        print("=" * 60)
        print(f"Código: {hdi_request.OficinaTerceiro.Codigo}")
        print(f"Tipo de Oficina: {hdi_request.OficinaTerceiro.TipoOficina}")
        print(f"Valor: {hdi_request.OficinaTerceiro.Valor}")
        print(f"Valor Líquido Estimativa Complementar: {hdi_request.OficinaTerceiro.ValorLiquidoEstimativaComplementar}")
        print(f"Valor Líquido Estimativa Fornecimento Peças: {hdi_request.OficinaTerceiro.ValorLiquidoEstimativaFornecimentoPecas}")
        
        print("\n" + "=" * 60)
        print("CONDUTOR")
        print("=" * 60)
        print(f"Data de Nascimento: {hdi_request.Condutor.DataNascimento}")
        print(f"Indicador Segurado: {hdi_request.Condutor.IndicadorSegurado}")
        print(f"CPF/CNPJ Condutor: {hdi_request.Condutor.CPFCNPJCondutor}")
        print(f"Telefone Condutor: {hdi_request.Condutor.TelefoneCondutor}")
        print(f"Celular Condutor: {hdi_request.Condutor.CelularCondutor}")
        print(f"Email Condutor: {hdi_request.Condutor.EmailCondutor}")
        print(f"Endereço Condutor: {hdi_request.Condutor.EnderecoCondutor}")
        print(f"Sexo: {hdi_request.Condutor.Sexo}")
        print(f"Tipo: {hdi_request.Condutor.Tipo}")
        print(f"Indicador Condutor Sinistro Possui Cotação: {hdi_request.Condutor.IndicadorCondutorSinistroPossuiCotacao}")
        print(f"Indicador Condutor Sinistro Igual Condutor Principal: {hdi_request.Condutor.IndicadorCondutorSinistroIgualCondutorPrincipal}")
        print(f"Indicador Condutor Sinistro Menor 25 Anos: {hdi_request.Condutor.IndicadorCondutorSinistroMenor25Anos}")
        
        print("\n" + "=" * 60)
        print("REGISTROS NACIONAL SINISTRO")
        print("=" * 60)
        print(f"Registros Nacional Sinistro Segurado: {hdi_request.RegistrosNacionalSinistroSegurado}")
        print(f"Registros Nacional Sinistro Terceiro: {hdi_request.RegistrosNacionalSinistroTerceiro}")
        
        print("\n" + "=" * 60)
        print("APÓLICE")
        print("=" * 60)
        print(f"Código do Ramo: {hdi_request.Apolice.CodigoRamoContrato}")
        print(f"Data Início Vigência: {hdi_request.Apolice.DataInicioVigencia}")
        print(f"Data Fim Vigência: {hdi_request.Apolice.DataFimVigencia}")
        print(f"Tipo Utilização Veículo Particular: {hdi_request.Apolice.TipoUtilizacaoVeiculoParticular}")
        print(f"Valor Total IS: {hdi_request.Apolice.Coberturas.ValorTotalIS}")
        print(f"RCF Danos Materiais: {hdi_request.Apolice.Coberturas.RcfDanosMateriais['ValorIS']}")
        print(f"Básica - Estimativa Líquida: {hdi_request.Apolice.Coberturas.Basica['EstimativaLiquida']}")
        print(f"Básica - Valor IS: {hdi_request.Apolice.Coberturas.Basica['ValorIS']}")
        
        print("\n" + "=" * 60)
        print("INDICADORES FINAIS")
        print("=" * 60)
        print(f"Indicador Corretor Lista Restritiva: {hdi_request.IndicadorCorretorListaRestritiva}")
        print(f"Indicador CPF/CNPJ Lista Restritiva: {hdi_request.IndicadorCPFCNPJListaRestritiva}")
        print(f"Indicador Ocorrência Segurado: {hdi_request.IndicadorOcorrenciaSegurado}")
        print(f"Total Orçamento Terceiros: {hdi_request.TotalOrcamentoTerceiros}")
        
        print("\n" + "=" * 60)
        print("EXEMPLO HDI CONCLUÍDO COM SUCESSO!")
        print("=" * 60)
        
    except FileNotFoundError:
        print(f"Erro: Arquivo {HDI_JSON_FILE} não encontrado!")
    except json.JSONDecodeError as e:
        print(f"Erro ao fazer parse do JSON: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")


def main() -> None:
    """Main function that demonstrates both Yelum and HDI request dataclasses usage.
    
    This function orchestrates the demonstration of both systems, showing
    how the unified dataclass structure works for different insurance systems.
    """
    print("=" * 80)
    print("DEMONSTRAÇÃO UNIFICADA - YELUM E HDI REQUEST DATACLASSES")
    print("=" * 80)
    print("Este exemplo demonstra o uso das dataclasses para ambos os sistemas:")
    print("- YelumRequest: Sistema Yelum com campos específicos")
    print("- HdiRequest: Sistema HDI com campos específicos")
    print("- Classes base comuns: Campos compartilhados entre os sistemas")
    print("=" * 80)
    
    # Demonstrate Yelum usage
    demonstrate_yelum_usage()
    
    # Demonstrate HDI usage
    demonstrate_hdi_usage()
    
    print("\n" + "=" * 80)
    print("DEMONSTRAÇÃO UNIFICADA CONCLUÍDA COM SUCESSO!")
    print("=" * 80)
    print("Ambos os sistemas foram demonstrados com sucesso:")
    print("✅ YelumRequest - Carregado e exibido")
    print("✅ HdiRequest - Carregado e exibido")
    print("✅ Classes base comuns - Funcionando corretamente")
    print("✅ Herança - Campos comuns e específicos separados")
    print("=" * 80)


if __name__ == "__main__":
    main()
