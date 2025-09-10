import json
from yelum_dataclasses import YelumRequest


def load_yelum_request_from_json(json_file_path: str) -> YelumRequest:
    """
    Load a YelumRequest object from a JSON file.
    
    Args:
        json_file_path: Path to the JSON file
        
    Returns:
        YelumRequest dataclass instance
    """
    return YelumRequest.from_json_file(json_file_path)


def main():
    """
    Example usage of the YelumRequest dataclasses - apenas leitura e impressão.
    """
    try:
        # Load the JSON data into a YelumRequest object
        print("Carregando YelumRequest do JSON...")
        yelum_request = load_yelum_request_from_json('yelum_request.json')
        
        print("=" * 60)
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
        

        
    except FileNotFoundError:
        print("Erro: Arquivo yelum_request.json não encontrado!")
    except json.JSONDecodeError as e:
        print(f"Erro ao fazer parse do JSON: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")


if __name__ == "__main__":
    main()
