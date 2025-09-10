"""HDI-specific dataclasses for insurance requests.

This module contains dataclasses specific to the HDI insurance system,
inheriting from common base classes and adding HDI-specific fields.
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any
import json

from common_dataclasses import (
    CoberturasApolice, ApoliceHDI, LaudoSegurado, VeiculoTerceiroBase,
    VeiculoSeguradoBase, AvisoSeguradoBase, AvisoTerceiroBase, OficinaSeguradoBase,
    OficinaTerceiroBase, CondutorBase
)

__all__ = [
    'VeiculoSeguradoHDI', 'VeiculoTerceiroHDI', 'AvisoSeguradoHDI', 'AvisoTerceiroHDI',
    'OficinaSeguradoHDI', 'OficinaTerceiroHDI', 'CondutorHDI', 'HdiRequest'
]


# Dataclasses específicas para HDI

@dataclass
class VeiculoSeguradoHDI(VeiculoSeguradoBase):
    """Veículo segurado específico para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        LaudoSegurado: Dados do laudo do segurado
        DescricaoCategoriaTarifaria: Descrição da categoria tarifária
        IndicadorListaRestritiva: Indica se está em lista restritiva
        IndicadorLeilao: Indica se é de leilão
        IndicadorMoto: Indica se é moto
        QuantidadeSinistrosRNS: Quantidade de sinistros no RNS
        Chassi: Número do chassi
        Placa: Placa do veículo
        PossuiVistoriaPendente: Indica se possui vistoria pendente
    """
    LaudoSegurado: LaudoSegurado
    DescricaoCategoriaTarifaria: str
    IndicadorListaRestritiva: bool
    IndicadorLeilao: bool
    IndicadorMoto: bool
    QuantidadeSinistrosRNS: int
    Chassi: str
    Placa: str
    PossuiVistoriaPendente: bool


@dataclass
class VeiculoTerceiroHDI(VeiculoTerceiroBase):
    """Veículo terceiro específico para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        Placa: Placa do veículo
        Chassi: Número do chassi
        DescricaoCategoriaTarifaria: Descrição da categoria tarifária
        IndicadorListaRestritiva: Indica se está em lista restritiva
        IndicadorLeilao: Indica se é de leilão
        IndicadorMoto: Indica se é moto
        QuantidadeSinistrosRNS: Quantidade de sinistros no RNS
    """
    Placa: str
    Chassi: str
    DescricaoCategoriaTarifaria: str
    IndicadorListaRestritiva: bool
    IndicadorLeilao: bool
    IndicadorMoto: bool
    QuantidadeSinistrosRNS: int


@dataclass
class AvisoSeguradoHDI(AvisoSeguradoBase):
    """Aviso segurado específico para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        CodigoComplentoCausa: Código complemento da causa
        TelefoneSegurado: Telefone do segurado
        CelularSegurado: Celular do segurado
        CelularSMS: Celular para SMS
        EmailSegurado: Email do segurado
        CPFCNPJSegurado: CPF/CNPJ do segurado
        QuantidadeTotalTerceirosEnvolvidos: Quantidade total de terceiros envolvidos
    """
    CodigoComplentoCausa: int
    TelefoneSegurado: str
    CelularSegurado: str
    CelularSMS: str
    EmailSegurado: str
    CPFCNPJSegurado: str
    QuantidadeTotalTerceirosEnvolvidos: int


@dataclass
class AvisoTerceiroHDI(AvisoTerceiroBase):
    """Aviso terceiro específico para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        CodigoComplentoCausa: Código complemento da causa
        TelefoneTerceiro: Telefone do terceiro
        CelularTerceiro: Celular do terceiro
        CelularSMS: Celular para SMS
        EmailTerceiro: Email do terceiro
        CPFCNPJTerceiro: CPF/CNPJ do terceiro
        EnderecoTerceiro: Endereço do terceiro
    """
    CodigoComplentoCausa: int
    TelefoneTerceiro: str
    CelularTerceiro: str
    CelularSMS: str
    EmailTerceiro: str
    CPFCNPJTerceiro: str
    EnderecoTerceiro: str


@dataclass
class OficinaSeguradoHDI(OficinaSeguradoBase):
    """Oficina segurado específica para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        TipoOficina: Tipo da oficina
    """
    TipoOficina: str


@dataclass
class OficinaTerceiroHDI(OficinaTerceiroBase):
    """Oficina terceiro específica para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        TipoOficina: Tipo da oficina
    """
    TipoOficina: str


@dataclass
class CondutorHDI(CondutorBase):
    """Condutor específico para HDI.
    
    Herda campos comuns e adiciona campos específicos do sistema HDI.
    
    Attributes:
        CPFCNPJCondutor: CPF/CNPJ do condutor
        TelefoneCondutor: Telefone do condutor
        CelularCondutor: Celular do condutor
        EmailCondutor: Email do condutor
        EnderecoCondutor: Endereço do condutor
    """
    CPFCNPJCondutor: str
    TelefoneCondutor: str
    CelularCondutor: str
    EmailCondutor: str
    EnderecoCondutor: str


@dataclass
class HdiRequest:
    """Classe principal para requisições do sistema HDI.
    
    Contém todos os dados necessários para processar uma requisição no sistema HDI,
    incluindo informações do veículo, segurado, condutor, avisos, oficinas e apólice.
    """
    DataInicioVigenciaApolice: str
    DataNascimentoSegurado: str
    IndicadorElegivelVistoriaDomicilio: bool
    IndicadorElegivelReferenciada: bool
    IndicadorElegivelFornecimento: bool
    IDTipoLiquidacao: int
    SeguradoAssumeCulpa: str
    IndicadorTipoPrestadorInterno: bool
    IndicadorTipoPrestadorPeritoInterno: bool
    TipoRenovacao: int
    ValorFranquiaSegurado: int
    IndicadorTerceirosEnvolvidos: bool
    VeiculoSegurado: VeiculoSeguradoHDI
    VeiculoTerceiro: VeiculoTerceiroHDI
    AvisoSegurado: AvisoSeguradoHDI
    AvisoTerceiro: AvisoTerceiroHDI
    OficinaSegurado: OficinaSeguradoHDI
    OficinaTerceiro: OficinaTerceiroHDI
    Condutor: CondutorHDI
    RegistrosNacionalSinistroSegurado: int
    RegistrosNacionalSinistroTerceiro: int
    Apolice: ApoliceHDI
    IndicadorCorretorListaRestritiva: bool
    IndicadorCPFCNPJListaRestritiva: bool
    IndicadorOcorrenciaSegurado: bool
    TotalOrcamentoTerceiros: int

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'HdiRequest':
        """Create a HdiRequest instance from a dictionary.
        
        Properly converts nested objects and validates required fields.
        
        Args:
            data: Dictionary containing the request data
            
        Returns:
            HdiRequest instance with properly converted nested objects
            
        Raises:
            KeyError: If required fields are missing
            ValueError: If data validation fails
        """
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary")
            
        # Make a copy to avoid modifying the original data
        data = data.copy()
        
        # Convert VeiculoSegurado
        veiculo_segurado_data = data['VeiculoSegurado'].copy()
        laudo_data = veiculo_segurado_data['LaudoSegurado']
        veiculo_segurado_data['LaudoSegurado'] = LaudoSegurado(**laudo_data)
        data['VeiculoSegurado'] = VeiculoSeguradoHDI(**veiculo_segurado_data)
        
        # Convert VeiculoTerceiro
        data['VeiculoTerceiro'] = VeiculoTerceiroHDI(**data['VeiculoTerceiro'])
        
        # Convert AvisoSegurado
        data['AvisoSegurado'] = AvisoSeguradoHDI(**data['AvisoSegurado'])
        
        # Convert AvisoTerceiro
        data['AvisoTerceiro'] = AvisoTerceiroHDI(**data['AvisoTerceiro'])
        
        # Convert OficinaSegurado
        data['OficinaSegurado'] = OficinaSeguradoHDI(**data['OficinaSegurado'])
        
        # Convert OficinaTerceiro
        data['OficinaTerceiro'] = OficinaTerceiroHDI(**data['OficinaTerceiro'])
        
        # Convert Condutor
        data['Condutor'] = CondutorHDI(**data['Condutor'])
        
        # Convert Apolice
        apolice_data = data['Apolice'].copy()
        coberturas_data = apolice_data['Coberturas']
        apolice_data['Coberturas'] = CoberturasApolice(**coberturas_data)
        data['Apolice'] = ApoliceHDI(**apolice_data)
        
        return cls(**data)

    @classmethod
    def from_json_file(cls, json_file_path: str) -> 'HdiRequest':
        """Create a HdiRequest instance from a JSON file.
        
        Args:
            json_file_path: Path to the JSON file
            
        Returns:
            HdiRequest instance
            
        Raises:
            FileNotFoundError: If the JSON file is not found
            json.JSONDecodeError: If the JSON file is invalid
            ValueError: If data validation fails
        """
        try:
            with open(json_file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            return cls.from_dict(data)
        except FileNotFoundError:
            raise FileNotFoundError(f"JSON file not found: {json_file_path}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON in file {json_file_path}: {e.msg}", e.doc, e.pos)
