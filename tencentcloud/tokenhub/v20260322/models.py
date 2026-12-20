# -*- coding: utf8 -*-
# Copyright (c) 2017-2025 Tencent. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import warnings

from tencentcloud.common.abstract_model import AbstractModel


class ApiKeyDetail(AbstractModel):
    r"""API key details

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID.
        :type ApiKeyId: str
        :param _Name: Name
        :type Name: str
        :param _ApiKey: API key value. The API returns a masked value.
        :type ApiKey: str
        :param _Remark: Remarks.
        :type Remark: str
        :param _Platform: Platform type. Currently supported value: maas
        :type Platform: str
        :param _Uin: Root account.
        :type Uin: str
        :param _SubUin: Sub-account.
        :type SubUin: str
        :param _Status: Status. Valid values: enable, disable.
        :type Status: str
        :param _BindType: Binding type. Valid values: all (all models and services), model_all_endpoint_custom (all models + custom services), model_custom_endpoint_all (custom models + all services), model_custom_endpoint_custom (custom models + custom services).
        :type BindType: str
        :param _CreateTime: Creation time. Format: YYYY-MM-DD HH:mm:ss.
        :type CreateTime: str
        :param _UpdateTime: Update time. Format: YYYY-MM-DD HH:mm:ss.
        :type UpdateTime: str
        :param _AppId: Application ID.
        :type AppId: str
        :param _Editable: Whether it is editable. true means editable, false means non-editable.
        :type Editable: bool
        :param _BindingItems: List of bound resources. Distinguishes between endpoint and model types.
        :type BindingItems: list of BindingItem
        :param _IpWhitelist: IP allowlist. IPv4 and CIDR formats are supported. An empty array indicates no IP restriction.
        :type IpWhitelist: list of str
        :param _Creator: When Platform is maas, this field is empty.
        :type Creator: str
        :param _QuotaSet: Token quota information in multiple dimensions. This field is not returned if no quota is configured.
        :type QuotaSet: list of QuotaInfo
        :param _QuotaStatus: Token quota status. An empty string means no quota package is configured. `active` means configured and currently available. `inactive` means configured but quota exhausted.
        :type QuotaStatus: str
        """
        self._ApiKeyId = None
        self._Name = None
        self._ApiKey = None
        self._Remark = None
        self._Platform = None
        self._Uin = None
        self._SubUin = None
        self._Status = None
        self._BindType = None
        self._CreateTime = None
        self._UpdateTime = None
        self._AppId = None
        self._Editable = None
        self._BindingItems = None
        self._IpWhitelist = None
        self._Creator = None
        self._QuotaSet = None
        self._QuotaStatus = None

    @property
    def ApiKeyId(self):
        r"""API Key ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Name(self):
        r"""Name
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ApiKey(self):
        r"""API key value. The API returns a masked value.
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Remark(self):
        r"""Remarks.
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Platform(self):
        r"""Platform type. Currently supported value: maas
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Uin(self):
        r"""Root account.
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def SubUin(self):
        r"""Sub-account.
        :rtype: str
        """
        return self._SubUin

    @SubUin.setter
    def SubUin(self, SubUin):
        self._SubUin = SubUin

    @property
    def Status(self):
        r"""Status. Valid values: enable, disable.
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BindType(self):
        r"""Binding type. Valid values: all (all models and services), model_all_endpoint_custom (all models + custom services), model_custom_endpoint_all (custom models + all services), model_custom_endpoint_custom (custom models + custom services).
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def CreateTime(self):
        r"""Creation time. Format: YYYY-MM-DD HH:mm:ss.
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""Update time. Format: YYYY-MM-DD HH:mm:ss.
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def AppId(self):
        r"""Application ID.
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Editable(self):
        r"""Whether it is editable. true means editable, false means non-editable.
        :rtype: bool
        """
        return self._Editable

    @Editable.setter
    def Editable(self, Editable):
        self._Editable = Editable

    @property
    def BindingItems(self):
        r"""List of bound resources. Distinguishes between endpoint and model types.
        :rtype: list of BindingItem
        """
        return self._BindingItems

    @BindingItems.setter
    def BindingItems(self, BindingItems):
        self._BindingItems = BindingItems

    @property
    def IpWhitelist(self):
        r"""IP allowlist. IPv4 and CIDR formats are supported. An empty array indicates no IP restriction.
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def Creator(self):
        r"""When Platform is maas, this field is empty.
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def QuotaSet(self):
        r"""Token quota information in multiple dimensions. This field is not returned if no quota is configured.
        :rtype: list of QuotaInfo
        """
        return self._QuotaSet

    @QuotaSet.setter
    def QuotaSet(self, QuotaSet):
        self._QuotaSet = QuotaSet

    @property
    def QuotaStatus(self):
        r"""Token quota status. An empty string means no quota package is configured. `active` means configured and currently available. `inactive` means configured but quota exhausted.
        :rtype: str
        """
        return self._QuotaStatus

    @QuotaStatus.setter
    def QuotaStatus(self, QuotaStatus):
        self._QuotaStatus = QuotaStatus


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Name = params.get("Name")
        self._ApiKey = params.get("ApiKey")
        self._Remark = params.get("Remark")
        self._Platform = params.get("Platform")
        self._Uin = params.get("Uin")
        self._SubUin = params.get("SubUin")
        self._Status = params.get("Status")
        self._BindType = params.get("BindType")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._AppId = params.get("AppId")
        self._Editable = params.get("Editable")
        if params.get("BindingItems") is not None:
            self._BindingItems = []
            for item in params.get("BindingItems"):
                obj = BindingItem()
                obj._deserialize(item)
                self._BindingItems.append(obj)
        self._IpWhitelist = params.get("IpWhitelist")
        self._Creator = params.get("Creator")
        if params.get("QuotaSet") is not None:
            self._QuotaSet = []
            for item in params.get("QuotaSet"):
                obj = QuotaInfo()
                obj._deserialize(item)
                self._QuotaSet.append(obj)
        self._QuotaStatus = params.get("QuotaStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchCreateFailedItem(AbstractModel):
    r"""Batch create failed items

    """

    def __init__(self):
        r"""
        :param _Index: Serial number of the failed item (starting from 1, corresponding to the suffix number).
        :type Index: int
        :param _Name: Name of the failed item.
        :type Name: str
        :param _Reason: Failure reason.
        :type Reason: str
        """
        self._Index = None
        self._Name = None
        self._Reason = None

    @property
    def Index(self):
        r"""Serial number of the failed item (starting from 1, corresponding to the suffix number).
        :rtype: int
        """
        return self._Index

    @Index.setter
    def Index(self, Index):
        self._Index = Index

    @property
    def Name(self):
        r"""Name of the failed item.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Reason(self):
        r"""Failure reason.
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason


    def _deserialize(self, params):
        self._Index = params.get("Index")
        self._Name = params.get("Name")
        self._Reason = params.get("Reason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindingItem(AbstractModel):
    r"""Bind a resource item

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>Resource ID (model ID or service ID).</p>
        :type ResourceId: str
        :param _ResourceType: <p>Resource type. Value: endpoint (inference service), model. It is recommended to bind endpoint. Binding model is about to go offline. API keys already bound to model are still usable, but the console will not show the model bound list.</p><p>Enumeration values:</p><ul><li>endpoint: bind to endpoint (default inference service or custom inference service)</li></ul>
        :type ResourceType: str
        :param _Status: <p>Resource status</p>
        :type Status: str
        """
        self._ResourceId = None
        self._ResourceType = None
        self._Status = None

    @property
    def ResourceId(self):
        r"""<p>Resource ID (model ID or service ID).</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ResourceType(self):
        r"""<p>Resource type. Value: endpoint (inference service), model. It is recommended to bind endpoint. Binding model is about to go offline. API keys already bound to model are still usable, but the console will not show the model bound list.</p><p>Enumeration values:</p><ul><li>endpoint: bind to endpoint (default inference service or custom inference service)</li></ul>
        :rtype: str
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Status(self):
        r"""<p>Resource status</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._ResourceType = params.get("ResourceType")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApiKeyRequest(AbstractModel):
    r"""CreateApiKey request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyName: <p>API key name. It cannot be modified after creation.</p>
        :type ApiKeyName: str
        :param _Platform: <p>Platform type. Value: maas</p>
        :type Platform: str
        :param _BindType: <p>Binding type. Value: all (all models and access points), model_custom_endpoint_custom (custom model + custom access point).</p><p>Enumeration values:</p><ul><li>all: All models and access points</li><li>model_custom_endpoint_custom: Custom model + custom access point</li></ul>
        :type BindType: str
        :param _Remark: <p>Remark information.</p>
        :type Remark: str
        :param _Status: <p>Initial status. Valid values: enable, disable. Default if not passed: enable.</p>
        :type Status: str
        :param _Bindings: <p>Resource bound list (mix of model and endpoint). Each item requires explicitly specifying ResourceType. Leave it empty when BindType is all; required when BindType is model_custom_endpoint_custom.</p>
        :type Bindings: list of BindingItem
        :param _IpWhitelist: <p>IP allowlist. Supports IPv4 (for example, 1.2.3.4) and CIDR (for example, 10.0.0.0/24) formats. IPv6 is not currently supported. Up to 50 entries, duplicates not supported. Passing no value or an empty array indicates no IP restriction.</p>
        :type IpWhitelist: list of str
        :param _Quotas: <p>Token quota configuration dimension list. Optional. If not passed, quota is disabled.</p>
        :type Quotas: list of QuotaCreateItem
        """
        self._ApiKeyName = None
        self._Platform = None
        self._BindType = None
        self._Remark = None
        self._Status = None
        self._Bindings = None
        self._IpWhitelist = None
        self._Quotas = None

    @property
    def ApiKeyName(self):
        r"""<p>API key name. It cannot be modified after creation.</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def Platform(self):
        r"""<p>Platform type. Value: maas</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def BindType(self):
        r"""<p>Binding type. Value: all (all models and access points), model_custom_endpoint_custom (custom model + custom access point).</p><p>Enumeration values:</p><ul><li>all: All models and access points</li><li>model_custom_endpoint_custom: Custom model + custom access point</li></ul>
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def Remark(self):
        r"""<p>Remark information.</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Status(self):
        r"""<p>Initial status. Valid values: enable, disable. Default if not passed: enable.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Bindings(self):
        r"""<p>Resource bound list (mix of model and endpoint). Each item requires explicitly specifying ResourceType. Leave it empty when BindType is all; required when BindType is model_custom_endpoint_custom.</p>
        :rtype: list of BindingItem
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings

    @property
    def IpWhitelist(self):
        r"""<p>IP allowlist. Supports IPv4 (for example, 1.2.3.4) and CIDR (for example, 10.0.0.0/24) formats. IPv6 is not currently supported. Up to 50 entries, duplicates not supported. Passing no value or an empty array indicates no IP restriction.</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def Quotas(self):
        r"""<p>Token quota configuration dimension list. Optional. If not passed, quota is disabled.</p>
        :rtype: list of QuotaCreateItem
        """
        return self._Quotas

    @Quotas.setter
    def Quotas(self, Quotas):
        self._Quotas = Quotas


    def _deserialize(self, params):
        self._ApiKeyName = params.get("ApiKeyName")
        self._Platform = params.get("Platform")
        self._BindType = params.get("BindType")
        self._Remark = params.get("Remark")
        self._Status = params.get("Status")
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = BindingItem()
                obj._deserialize(item)
                self._Bindings.append(obj)
        self._IpWhitelist = params.get("IpWhitelist")
        if params.get("Quotas") is not None:
            self._Quotas = []
            for item in params.get("Quotas"):
                obj = QuotaCreateItem()
                obj._deserialize(item)
                self._Quotas.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApiKeyResponse(AbstractModel):
    r"""CreateApiKey response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>apikey id</p>
        :type ApiKeyId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""<p>apikey id</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._RequestId = params.get("RequestId")


class CreateApiKeysResultItem(AbstractModel):
    r"""Batch create succeeded items

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: APIKey ID.
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""APIKey ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlossaryEntriesRequest(AbstractModel):
    r"""CreateGlossaryEntries request structure.

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID. You can obtain it through the DescribeGlossaries API.
        :type GlossaryId: str
        :param _Entries: Terminology entry list. Up to 100 at a time.
        :type Entries: list of GlossaryEntryInput
        """
        self._GlossaryId = None
        self._Entries = None

    @property
    def GlossaryId(self):
        r"""Termbase ID. You can obtain it through the DescribeGlossaries API.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Entries(self):
        r"""Terminology entry list. Up to 100 at a time.
        :rtype: list of GlossaryEntryInput
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryInput()
                obj._deserialize(item)
                self._Entries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlossaryEntriesResponse(AbstractModel):
    r"""CreateGlossaryEntries response structure.

    """

    def __init__(self):
        r"""
        :param _Entries: Entry list of successfully created terminology.
        :type Entries: list of GlossaryEntryItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Entries = None
        self._RequestId = None

    @property
    def Entries(self):
        r"""Entry list of successfully created terminology.
        :rtype: list of GlossaryEntryItem
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryItem()
                obj._deserialize(item)
                self._Entries.append(obj)
        self._RequestId = params.get("RequestId")


class CreateGlossaryRequest(AbstractModel):
    r"""CreateGlossary request structure.

    """

    def __init__(self):
        r"""
        :param _Name: Terminology library name. Maximum 50 characters.
        :type Name: str
        :param _Source: Source language code. Maximum 16 characters. For example: zh (Chinese), en (English).
        :type Source: str
        :param _Target: Code of the target language. Maximum 16 characters. For example: zh (Chinese), en (English).
        :type Target: str
        :param _Description: Terminology repository description. Maximum length: 255 characters.
        :type Description: str
        """
        self._Name = None
        self._Source = None
        self._Target = None
        self._Description = None

    @property
    def Name(self):
        r"""Terminology library name. Maximum 50 characters.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Source(self):
        r"""Source language code. Maximum 16 characters. For example: zh (Chinese), en (English).
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Target(self):
        r"""Code of the target language. Maximum 16 characters. For example: zh (Chinese), en (English).
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def Description(self):
        r"""Terminology repository description. Maximum length: 255 characters.
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Source = params.get("Source")
        self._Target = params.get("Target")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlossaryResponse(AbstractModel):
    r"""CreateGlossary response structure.

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID.
        :type GlossaryId: str
        :param _Name: Termbase name.
        :type Name: str
        :param _CreatedAt: Creation time. Unix timestamp (ms).
        :type CreatedAt: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._GlossaryId = None
        self._Name = None
        self._CreatedAt = None
        self._RequestId = None

    @property
    def GlossaryId(self):
        r"""Termbase ID.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Name(self):
        r"""Termbase name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def CreatedAt(self):
        r"""Creation time. Unix timestamp (ms).
        :rtype: int
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        self._Name = params.get("Name")
        self._CreatedAt = params.get("CreatedAt")
        self._RequestId = params.get("RequestId")


class CreateTokenPlanApiKeysRequest(AbstractModel):
    r"""CreateTokenPlanApiKeys request structure.

    """

    def __init__(self):
        r"""
        :param _TeamId: <p>Package ID. You can obtain it through the DescribeTokenPlanList API.</p>
        :type TeamId: str
        :param _ApiKeyName: <p>API key name, up to 128 characters. If the number of API keys created exceeds 1, the actual name format is {ApiKeyName}-{serial number} (for example, mykey-1, mykey-2).</p>
        :type ApiKeyName: str
        :param _Count: <p>Number of creations. Value range: 1–10.</p>
        :type Count: int
        :param _AllowedModels: <p>List of available models. If the package type is the enterprise edition professional package, this field is required. You can specify a Model or pass in "all". "all" means all models supported by the package are available for use. To specify specific models, pass in Model IDs. "all" and specific Model IDs cannot be specified at the same time. If the package type is the enterprise edition lite package, this field will be force overwritten to ["auto"] regardless of whether it is provided and what value is passed in.</p>
        :type AllowedModels: list of str
        :param _ExclusiveQuota: <p>Exclusive reserved quota. If not passed in, the value is `0`, which means no exclusive reserved quota is assigned to the API Key. Measurement units are as follows:</p><ul><li>If the package type is professional, the unit is point;</li><li>If the package type is lite, the unit is token.</li></ul>
        :type ExclusiveQuota: int
        :param _TotalQuota: <p>Total credit limit. -1 means unlimited. It must be -1 or greater than or equal to the current ExclusiveQuota of the API Key. If not passed, no upper limit is set. The units are as follows:</p><ul><li>For the professional package type, the unit is points;</li><li>For the lite package type, the unit is tokens.</li></ul>
        :type TotalQuota: int
        :param _TPM: <p>TPM (Tokens Per Minute) limit. If not passed, the plan-level TPM is used. Must be >= 0 and <= the package TPM.</p>
        :type TPM: int
        :param _IpWhitelist: <p>IP allowlist. Supports IPv4 single address (for example, 1.2.3.4) and IPv4 CIDR (for example, 10.0.0.0/24) formats. Up to 50 entries, duplicates not allowed; IPv6 and IP range are not supported. If not passed or an empty array is passed, no restriction is applied. During batch creation, all APIKeys share the same allowlist.</p>
        :type IpWhitelist: list of str
        :param _OverageEnabled: <p>Whether to enable excess pay-as-you-go billing. The default value is false. Once enabled, if the APIKey usage reaches the total credit limit and the used model has pay-as-you-go billing enabled, it will automatically switch to pay-as-you-go billing mode. This part will be billed additionally based on the pay-as-you-go price of the used model. If not enabled, calls will report an error after the usage reaches the limit.</p>
        :type OverageEnabled: bool
        """
        self._TeamId = None
        self._ApiKeyName = None
        self._Count = None
        self._AllowedModels = None
        self._ExclusiveQuota = None
        self._TotalQuota = None
        self._TPM = None
        self._IpWhitelist = None
        self._OverageEnabled = None

    @property
    def TeamId(self):
        r"""<p>Package ID. You can obtain it through the DescribeTokenPlanList API.</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def ApiKeyName(self):
        r"""<p>API key name, up to 128 characters. If the number of API keys created exceeds 1, the actual name format is {ApiKeyName}-{serial number} (for example, mykey-1, mykey-2).</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def Count(self):
        r"""<p>Number of creations. Value range: 1–10.</p>
        :rtype: int
        """
        return self._Count

    @Count.setter
    def Count(self, Count):
        self._Count = Count

    @property
    def AllowedModels(self):
        r"""<p>List of available models. If the package type is the enterprise edition professional package, this field is required. You can specify a Model or pass in "all". "all" means all models supported by the package are available for use. To specify specific models, pass in Model IDs. "all" and specific Model IDs cannot be specified at the same time. If the package type is the enterprise edition lite package, this field will be force overwritten to ["auto"] regardless of whether it is provided and what value is passed in.</p>
        :rtype: list of str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def ExclusiveQuota(self):
        r"""<p>Exclusive reserved quota. If not passed in, the value is `0`, which means no exclusive reserved quota is assigned to the API Key. Measurement units are as follows:</p><ul><li>If the package type is professional, the unit is point;</li><li>If the package type is lite, the unit is token.</li></ul>
        :rtype: int
        """
        return self._ExclusiveQuota

    @ExclusiveQuota.setter
    def ExclusiveQuota(self, ExclusiveQuota):
        self._ExclusiveQuota = ExclusiveQuota

    @property
    def TotalQuota(self):
        r"""<p>Total credit limit. -1 means unlimited. It must be -1 or greater than or equal to the current ExclusiveQuota of the API Key. If not passed, no upper limit is set. The units are as follows:</p><ul><li>For the professional package type, the unit is points;</li><li>For the lite package type, the unit is tokens.</li></ul>
        :rtype: int
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def TPM(self):
        r"""<p>TPM (Tokens Per Minute) limit. If not passed, the plan-level TPM is used. Must be >= 0 and <= the package TPM.</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def IpWhitelist(self):
        r"""<p>IP allowlist. Supports IPv4 single address (for example, 1.2.3.4) and IPv4 CIDR (for example, 10.0.0.0/24) formats. Up to 50 entries, duplicates not allowed; IPv6 and IP range are not supported. If not passed or an empty array is passed, no restriction is applied. During batch creation, all APIKeys share the same allowlist.</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def OverageEnabled(self):
        r"""<p>Whether to enable excess pay-as-you-go billing. The default value is false. Once enabled, if the APIKey usage reaches the total credit limit and the used model has pay-as-you-go billing enabled, it will automatically switch to pay-as-you-go billing mode. This part will be billed additionally based on the pay-as-you-go price of the used model. If not enabled, calls will report an error after the usage reaches the limit.</p>
        :rtype: bool
        """
        return self._OverageEnabled

    @OverageEnabled.setter
    def OverageEnabled(self, OverageEnabled):
        self._OverageEnabled = OverageEnabled


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._ApiKeyName = params.get("ApiKeyName")
        self._Count = params.get("Count")
        self._AllowedModels = params.get("AllowedModels")
        self._ExclusiveQuota = params.get("ExclusiveQuota")
        self._TotalQuota = params.get("TotalQuota")
        self._TPM = params.get("TPM")
        self._IpWhitelist = params.get("IpWhitelist")
        self._OverageEnabled = params.get("OverageEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateTokenPlanApiKeysResponse(AbstractModel):
    r"""CreateTokenPlanApiKeys response structure.

    """

    def __init__(self):
        r"""
        :param _Items: <p>List of successfully created items.</p>
        :type Items: list of CreateApiKeysResultItem
        :param _FailedItems: <p>Item list that failed to be created.</p>
        :type FailedItems: list of BatchCreateFailedItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Items = None
        self._FailedItems = None
        self._RequestId = None

    @property
    def Items(self):
        r"""<p>List of successfully created items.</p>
        :rtype: list of CreateApiKeysResultItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

    @property
    def FailedItems(self):
        r"""<p>Item list that failed to be created.</p>
        :rtype: list of BatchCreateFailedItem
        """
        return self._FailedItems

    @FailedItems.setter
    def FailedItems(self, FailedItems):
        self._FailedItems = FailedItems

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = CreateApiKeysResultItem()
                obj._deserialize(item)
                self._Items.append(obj)
        if params.get("FailedItems") is not None:
            self._FailedItems = []
            for item in params.get("FailedItems"):
                obj = BatchCreateFailedItem()
                obj._deserialize(item)
                self._FailedItems.append(obj)
        self._RequestId = params.get("RequestId")


class CreateTokenPlanTeamOrderAndBuyRequest(AbstractModel):
    r"""CreateTokenPlanTeamOrderAndBuy request structure.

    """

    def __init__(self):
        r"""
        :param _ProductType: <p>Package type. Value: enterprise (enterprise edition professional package), enterprise-auto (enterprise edition lite package).</p>
        :type ProductType: str
        :param _TeamName: <p>Package name. It can only contain Chinese, letters, digits, underscores, and hyphens. It must start with a Chinese character or a letter and end with a Chinese character, letter, or digit. The length should be 2-50 characters.</p>
        :type TeamName: str
        :param _TimeSpan: <p>Purchase duration. Unit: Month. It must be greater than 0, supporting 1 to 12 months.</p>
        :type TimeSpan: int
        :param _CreditOrToken: <p>Specification of the purchased package. If the package type is enterprise, the measurement unit is point; if the package type is enterprise-auto, the measurement unit is tokens.</p>
        :type CreditOrToken: int
        :param _EnableAutoRenew: <p>Whether to enable auto-renewal. Not enabled by default.</p>
        :type EnableAutoRenew: bool
        :param _TeamId: <p>Existing package ID (if not empty, the renewal process is performed; if empty, a new purchase is performed)</p>
        :type TeamId: str
        """
        self._ProductType = None
        self._TeamName = None
        self._TimeSpan = None
        self._CreditOrToken = None
        self._EnableAutoRenew = None
        self._TeamId = None

    @property
    def ProductType(self):
        r"""<p>Package type. Value: enterprise (enterprise edition professional package), enterprise-auto (enterprise edition lite package).</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def TeamName(self):
        r"""<p>Package name. It can only contain Chinese, letters, digits, underscores, and hyphens. It must start with a Chinese character or a letter and end with a Chinese character, letter, or digit. The length should be 2-50 characters.</p>
        :rtype: str
        """
        return self._TeamName

    @TeamName.setter
    def TeamName(self, TeamName):
        self._TeamName = TeamName

    @property
    def TimeSpan(self):
        r"""<p>Purchase duration. Unit: Month. It must be greater than 0, supporting 1 to 12 months.</p>
        :rtype: int
        """
        return self._TimeSpan

    @TimeSpan.setter
    def TimeSpan(self, TimeSpan):
        self._TimeSpan = TimeSpan

    @property
    def CreditOrToken(self):
        r"""<p>Specification of the purchased package. If the package type is enterprise, the measurement unit is point; if the package type is enterprise-auto, the measurement unit is tokens.</p>
        :rtype: int
        """
        return self._CreditOrToken

    @CreditOrToken.setter
    def CreditOrToken(self, CreditOrToken):
        self._CreditOrToken = CreditOrToken

    @property
    def EnableAutoRenew(self):
        r"""<p>Whether to enable auto-renewal. Not enabled by default.</p>
        :rtype: bool
        """
        return self._EnableAutoRenew

    @EnableAutoRenew.setter
    def EnableAutoRenew(self, EnableAutoRenew):
        self._EnableAutoRenew = EnableAutoRenew

    @property
    def TeamId(self):
        r"""<p>Existing package ID (if not empty, the renewal process is performed; if empty, a new purchase is performed)</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId


    def _deserialize(self, params):
        self._ProductType = params.get("ProductType")
        self._TeamName = params.get("TeamName")
        self._TimeSpan = params.get("TimeSpan")
        self._CreditOrToken = params.get("CreditOrToken")
        self._EnableAutoRenew = params.get("EnableAutoRenew")
        self._TeamId = params.get("TeamId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateTokenPlanTeamOrderAndBuyResponse(AbstractModel):
    r"""CreateTokenPlanTeamOrderAndBuy response structure.

    """

    def __init__(self):
        r"""
        :param _BigOrderId: <p>Tencent Cloud order ID. Used to associate all sub-orders under a purchase operation.</p>
        :type BigOrderId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._BigOrderId = None
        self._RequestId = None

    @property
    def BigOrderId(self):
        r"""<p>Tencent Cloud order ID. Used to associate all sub-orders under a purchase operation.</p>
        :rtype: str
        """
        return self._BigOrderId

    @BigOrderId.setter
    def BigOrderId(self, BigOrderId):
        self._BigOrderId = BigOrderId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BigOrderId = params.get("BigOrderId")
        self._RequestId = params.get("RequestId")


class DeleteApiKeyRequest(AbstractModel):
    r"""DeleteApiKey request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID.</p>
        :type ApiKeyId: str
        :param _Platform: <p>Platform type. Value: maas.</p>
        :type Platform: str
        """
        self._ApiKeyId = None
        self._Platform = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID.</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>Platform type. Value: maas.</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteApiKeyResponse(AbstractModel):
    r"""DeleteApiKey response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteEndpointRequest(AbstractModel):
    r"""DeleteEndpoint request structure.

    """


class DeleteEndpointResponse(AbstractModel):
    r"""DeleteEndpoint response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteGlossaryEntriesRequest(AbstractModel):
    r"""DeleteGlossaryEntries request structure.

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID. You can obtain it through the DescribeGlossaries API.
        :type GlossaryId: str
        :param _Entries: Terminology entry list to be deleted. Up to 200 at a time.
        :type Entries: list of DeleteGlossaryEntryInput
        """
        self._GlossaryId = None
        self._Entries = None

    @property
    def GlossaryId(self):
        r"""Termbase ID. You can obtain it through the DescribeGlossaries API.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Entries(self):
        r"""Terminology entry list to be deleted. Up to 200 at a time.
        :rtype: list of DeleteGlossaryEntryInput
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = DeleteGlossaryEntryInput()
                obj._deserialize(item)
                self._Entries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlossaryEntriesResponse(AbstractModel):
    r"""DeleteGlossaryEntries response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteGlossaryEntryInput(AbstractModel):
    r"""Delete a terminology entry

    """

    def __init__(self):
        r"""
        :param _EntryId: Term entry ID. You can obtain it through the DescribeGlossaryEntries API.
        :type EntryId: str
        """
        self._EntryId = None

    @property
    def EntryId(self):
        r"""Term entry ID. You can obtain it through the DescribeGlossaryEntries API.
        :rtype: str
        """
        return self._EntryId

    @EntryId.setter
    def EntryId(self, EntryId):
        self._EntryId = EntryId


    def _deserialize(self, params):
        self._EntryId = params.get("EntryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlossaryRequest(AbstractModel):
    r"""DeleteGlossary request structure.

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID. You can obtain it through the DescribeGlossaries API.
        :type GlossaryId: str
        """
        self._GlossaryId = None

    @property
    def GlossaryId(self):
        r"""Termbase ID. You can obtain it through the DescribeGlossaries API.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlossaryResponse(AbstractModel):
    r"""DeleteGlossary response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteTokenPlanApiKeyRequest(AbstractModel):
    r"""DeleteTokenPlanApiKey request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteTokenPlanApiKeyResponse(AbstractModel):
    r"""DeleteTokenPlanApiKey response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DescribeApiKeyListRequest(AbstractModel):
    r"""DescribeApiKeyList request structure.

    """

    def __init__(self):
        r"""
        :param _Platform: Platform type. Currently supported value: maas.
        :type Platform: str
        :param _Limit: Number of returned results. Default value: 20. Maximum value: 100.
        :type Limit: int
        :param _Offset: Offset. Default value: 0.
        :type Offset: int
        :param _Filters: Filter criteria list. Supported filter fields: apikeyId (API Key ID), apiKeyName (name), platform (platform type), status (status), bindType (binding type).
        :type Filters: list of RequestFilter
        :param _Sorts: List of sorting conditions. Supported sorting fields: apiKeyName.
        :type Sorts: list of RequestSort
        """
        self._Platform = None
        self._Limit = None
        self._Offset = None
        self._Filters = None
        self._Sorts = None

    @property
    def Platform(self):
        r"""Platform type. Currently supported value: maas.
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Limit(self):
        r"""Number of returned results. Default value: 20. Maximum value: 100.
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""Offset. Default value: 0.
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""Filter criteria list. Supported filter fields: apikeyId (API Key ID), apiKeyName (name), platform (platform type), status (status), bindType (binding type).
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""List of sorting conditions. Supported sorting fields: apiKeyName.
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Platform = params.get("Platform")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApiKeyListResponse(AbstractModel):
    r"""DescribeApiKeyList response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeySet: API key list.
        :type ApiKeySet: list of ApiKeyDetail
        :param _TotalCount: Total number of eligible API keys.
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKeySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ApiKeySet(self):
        r"""API key list.
        :rtype: list of ApiKeyDetail
        """
        return self._ApiKeySet

    @ApiKeySet.setter
    def ApiKeySet(self, ApiKeySet):
        self._ApiKeySet = ApiKeySet

    @property
    def TotalCount(self):
        r"""Total number of eligible API keys.
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApiKeySet") is not None:
            self._ApiKeySet = []
            for item in params.get("ApiKeySet"):
                obj = ApiKeyDetail()
                obj._deserialize(item)
                self._ApiKeySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeApiKeyRequest(AbstractModel):
    r"""DescribeApiKey request structure.

    """

    def __init__(self):
        r"""
        :param _Platform: Platform type. Currently supported value: maas
        :type Platform: str
        :param _ApiKeyId: API Key ID. Either this or ApiKey must be imported, with ApiKeyId prioritized.
        :type ApiKeyId: str
        :param _ApiKey: API key plaintext. Either this parameter or ApiKeyId must be passed in.
        :type ApiKey: str
        """
        self._Platform = None
        self._ApiKeyId = None
        self._ApiKey = None

    @property
    def Platform(self):
        r"""Platform type. Currently supported value: maas
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def ApiKeyId(self):
        r"""API Key ID. Either this or ApiKey must be imported, with ApiKeyId prioritized.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""API key plaintext. Either this parameter or ApiKeyId must be passed in.
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey


    def _deserialize(self, params):
        self._Platform = params.get("Platform")
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApiKeyResponse(AbstractModel):
    r"""DescribeApiKey response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID.
        :type ApiKeyId: str
        :param _Name: Name
        :type Name: str
        :param _ApiKey: API key value (plaintext).
        :type ApiKey: str
        :param _Remark: Remarks.
        :type Remark: str
        :param _Platform: Platform type. Enumerated values: maas
        :type Platform: str
        :param _Uin: Root account.
        :type Uin: str
        :param _SubUin: Sub-account.
        :type SubUin: str
        :param _Status: Status. Valid values: enable, disable.
        :type Status: str
        :param _BindType: Binding type. Valid values: all (all models and access points), model_all_endpoint_custom (all models + custom access points), model_custom_endpoint_all (custom models + all access points), model_custom_endpoint_custom (custom models + custom access points).
        :type BindType: str
        :param _CreateTime: Creation time. Format: YYYY-MM-DD HH:mm:ss.
        :type CreateTime: str
        :param _UpdateTime: Update time. Format: YYYY-MM-DD HH:mm:ss.
        :type UpdateTime: str
        :param _AppId: Application ID.
        :type AppId: str
        :param _Editable: Whether it is editable. true means editable, false means non-editable.
        :type Editable: bool
        :param _BindingItems: List of bound resources. Distinguishes between endpoint and model types.
        :type BindingItems: list of BindingItem
        :param _IpWhitelist: IP allowlist. IPv4 and CIDR formats are supported. An empty array indicates no IP restriction.
        :type IpWhitelist: list of str
        :param _Creator: This field is empty when Platform is maas.
        :type Creator: str
        :param _QuotaSet: Token quota multidimensional information. This field is not returned if no quota is configured.
        :type QuotaSet: list of QuotaInfo
        :param _QuotaStatus: Token quota status. An empty string means no quota package is configured. `active` means configured and currently available. `inactive` means configured but quota exhausted.
        :type QuotaStatus: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._Name = None
        self._ApiKey = None
        self._Remark = None
        self._Platform = None
        self._Uin = None
        self._SubUin = None
        self._Status = None
        self._BindType = None
        self._CreateTime = None
        self._UpdateTime = None
        self._AppId = None
        self._Editable = None
        self._BindingItems = None
        self._IpWhitelist = None
        self._Creator = None
        self._QuotaSet = None
        self._QuotaStatus = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Name(self):
        r"""Name
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ApiKey(self):
        r"""API key value (plaintext).
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Remark(self):
        r"""Remarks.
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Platform(self):
        r"""Platform type. Enumerated values: maas
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Uin(self):
        r"""Root account.
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def SubUin(self):
        r"""Sub-account.
        :rtype: str
        """
        return self._SubUin

    @SubUin.setter
    def SubUin(self, SubUin):
        self._SubUin = SubUin

    @property
    def Status(self):
        r"""Status. Valid values: enable, disable.
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BindType(self):
        r"""Binding type. Valid values: all (all models and access points), model_all_endpoint_custom (all models + custom access points), model_custom_endpoint_all (custom models + all access points), model_custom_endpoint_custom (custom models + custom access points).
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def CreateTime(self):
        r"""Creation time. Format: YYYY-MM-DD HH:mm:ss.
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""Update time. Format: YYYY-MM-DD HH:mm:ss.
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def AppId(self):
        r"""Application ID.
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Editable(self):
        r"""Whether it is editable. true means editable, false means non-editable.
        :rtype: bool
        """
        return self._Editable

    @Editable.setter
    def Editable(self, Editable):
        self._Editable = Editable

    @property
    def BindingItems(self):
        r"""List of bound resources. Distinguishes between endpoint and model types.
        :rtype: list of BindingItem
        """
        return self._BindingItems

    @BindingItems.setter
    def BindingItems(self, BindingItems):
        self._BindingItems = BindingItems

    @property
    def IpWhitelist(self):
        r"""IP allowlist. IPv4 and CIDR formats are supported. An empty array indicates no IP restriction.
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def Creator(self):
        r"""This field is empty when Platform is maas.
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def QuotaSet(self):
        r"""Token quota multidimensional information. This field is not returned if no quota is configured.
        :rtype: list of QuotaInfo
        """
        return self._QuotaSet

    @QuotaSet.setter
    def QuotaSet(self, QuotaSet):
        self._QuotaSet = QuotaSet

    @property
    def QuotaStatus(self):
        r"""Token quota status. An empty string means no quota package is configured. `active` means configured and currently available. `inactive` means configured but quota exhausted.
        :rtype: str
        """
        return self._QuotaStatus

    @QuotaStatus.setter
    def QuotaStatus(self, QuotaStatus):
        self._QuotaStatus = QuotaStatus

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Name = params.get("Name")
        self._ApiKey = params.get("ApiKey")
        self._Remark = params.get("Remark")
        self._Platform = params.get("Platform")
        self._Uin = params.get("Uin")
        self._SubUin = params.get("SubUin")
        self._Status = params.get("Status")
        self._BindType = params.get("BindType")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._AppId = params.get("AppId")
        self._Editable = params.get("Editable")
        if params.get("BindingItems") is not None:
            self._BindingItems = []
            for item in params.get("BindingItems"):
                obj = BindingItem()
                obj._deserialize(item)
                self._BindingItems.append(obj)
        self._IpWhitelist = params.get("IpWhitelist")
        self._Creator = params.get("Creator")
        if params.get("QuotaSet") is not None:
            self._QuotaSet = []
            for item in params.get("QuotaSet"):
                obj = QuotaInfo()
                obj._deserialize(item)
                self._QuotaSet.append(obj)
        self._QuotaStatus = params.get("QuotaStatus")
        self._RequestId = params.get("RequestId")


class DescribeEndpointRequest(AbstractModel):
    r"""DescribeEndpoint request structure.

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>Inference service ID. You can obtain it through the DescribeEndpointList API.</p>
        :type EndpointId: str
        """
        self._EndpointId = None

    @property
    def EndpointId(self):
        r"""<p>Inference service ID. You can obtain it through the DescribeEndpointList API.</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId


    def _deserialize(self, params):
        self._EndpointId = params.get("EndpointId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEndpointResponse(AbstractModel):
    r"""DescribeEndpoint response structure.

    """

    def __init__(self):
        r"""
        :param _Endpoint: <p>Inference service detail.</p>
        :type Endpoint: :class:`tencentcloud.tokenhub.v20260322.models.EndpointDetail`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Endpoint = None
        self._RequestId = None

    @property
    def Endpoint(self):
        r"""<p>Inference service detail.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.EndpointDetail`
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Endpoint") is not None:
            self._Endpoint = EndpointDetail()
            self._Endpoint._deserialize(params.get("Endpoint"))
        self._RequestId = params.get("RequestId")


class DescribeGlossariesRequest(AbstractModel):
    r"""DescribeGlossaries request structure.

    """

    def __init__(self):
        r"""
        :param _Limit: Number of returned results. Default value: 20. Maximum value: 100.
        :type Limit: int
        :param _Offset: Offset. Default value: 0.
        :type Offset: int
        :param _Filters: Filter criteria list. Supported filter fields: GlossaryId (Termbase ID), Name (name), Source (source language code), Target (target language code).
        :type Filters: list of RequestFilter
        :param _Sorts: List of sorting criteria. Supported sorting fields: CreatedTime (creation time) and UpdatedTime (update time).
        :type Sorts: list of RequestSort
        """
        self._Limit = None
        self._Offset = None
        self._Filters = None
        self._Sorts = None

    @property
    def Limit(self):
        r"""Number of returned results. Default value: 20. Maximum value: 100.
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""Offset. Default value: 0.
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""Filter criteria list. Supported filter fields: GlossaryId (Termbase ID), Name (name), Source (source language code), Target (target language code).
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""List of sorting criteria. Supported sorting fields: CreatedTime (creation time) and UpdatedTime (update time).
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGlossariesResponse(AbstractModel):
    r"""DescribeGlossaries response structure.

    """

    def __init__(self):
        r"""
        :param _Items: Terminology repository list.
        :type Items: list of GlossaryItem
        :param _TotalCount: Total number of eligible terminology databases.
        :type TotalCount: int
        :param _Current: Current page.
        :type Current: int
        :param _PageSize: Size per page.
        :type PageSize: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Items = None
        self._TotalCount = None
        self._Current = None
        self._PageSize = None
        self._RequestId = None

    @property
    def Items(self):
        r"""Terminology repository list.
        :rtype: list of GlossaryItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

    @property
    def TotalCount(self):
        r"""Total number of eligible terminology databases.
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Current(self):
        r"""Current page.
        :rtype: int
        """
        return self._Current

    @Current.setter
    def Current(self, Current):
        self._Current = Current

    @property
    def PageSize(self):
        r"""Size per page.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = GlossaryItem()
                obj._deserialize(item)
                self._Items.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._Current = params.get("Current")
        self._PageSize = params.get("PageSize")
        self._RequestId = params.get("RequestId")


class DescribeGlossaryEntriesRequest(AbstractModel):
    r"""DescribeGlossaryEntries request structure.

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID. You can obtain it through the DescribeGlossaries API.
        :type GlossaryId: str
        :param _Page: Page number. Default value: 1.
        :type Page: int
        :param _PageSize: Size per page. Default value: 20. Maximum value: 200.
        :type PageSize: int
        """
        self._GlossaryId = None
        self._Page = None
        self._PageSize = None

    @property
    def GlossaryId(self):
        r"""Termbase ID. You can obtain it through the DescribeGlossaries API.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Page(self):
        r"""Page number. Default value: 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Size per page. Default value: 20. Maximum value: 200.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGlossaryEntriesResponse(AbstractModel):
    r"""DescribeGlossaryEntries response structure.

    """

    def __init__(self):
        r"""
        :param _Entries: Terminology entry list.
        :type Entries: list of GlossaryEntryItem
        :param _Total: Total number of eligible terminology entries.
        :type Total: int
        :param _Page: Current page.
        :type Page: int
        :param _PageSize: Size per page.
        :type PageSize: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Entries = None
        self._Total = None
        self._Page = None
        self._PageSize = None
        self._RequestId = None

    @property
    def Entries(self):
        r"""Terminology entry list.
        :rtype: list of GlossaryEntryItem
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries

    @property
    def Total(self):
        r"""Total number of eligible terminology entries.
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Page(self):
        r"""Current page.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Size per page.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryItem()
                obj._deserialize(item)
                self._Entries.append(obj)
        self._Total = params.get("Total")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._RequestId = params.get("RequestId")


class DescribeModelCapabilityListRequest(AbstractModel):
    r"""DescribeModelCapabilityList request structure.

    """

    def __init__(self):
        r"""
        :param _Source: <p>API source. Value: Model (model plaza), ApiKey (inference service). Default value: Model.</p>
        :type Source: str
        :param _ModelId: <p>Model ID. If not passed, query all capabilities. If passed, query the capability of the specified model. You can obtain it through the DescribeModelList API.</p>
        :type ModelId: str
        :param _Limit: <p>Number of returned results. Default value: 20. Maximum value: 100.</p>
        :type Limit: int
        :param _Offset: <p>Offset. Default value: 0.</p>
        :type Offset: int
        :param _Filters: <p>Filter criteria list. Supported filter field: CapabilityName.</p>
        :type Filters: list of RequestFilter
        :param _Sorts: <p>Sorting criteria list.</p>
        :type Sorts: list of RequestSort
        """
        self._Source = None
        self._ModelId = None
        self._Limit = None
        self._Offset = None
        self._Filters = None
        self._Sorts = None

    @property
    def Source(self):
        r"""<p>API source. Value: Model (model plaza), ApiKey (inference service). Default value: Model.</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def ModelId(self):
        r"""<p>Model ID. If not passed, query all capabilities. If passed, query the capability of the specified model. You can obtain it through the DescribeModelList API.</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def Limit(self):
        r"""<p>Number of returned results. Default value: 20. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>Offset. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""<p>Filter criteria list. Supported filter field: CapabilityName.</p>
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""<p>Sorting criteria list.</p>
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Source = params.get("Source")
        self._ModelId = params.get("ModelId")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelCapabilityListResponse(AbstractModel):
    r"""DescribeModelCapabilityList response structure.

    """

    def __init__(self):
        r"""
        :param _CapabilitySet: <p>Ability list.</p>
        :type CapabilitySet: list of ModelCapability
        :param _TotalCount: <p>Total number of eligible capacities.</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._CapabilitySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def CapabilitySet(self):
        r"""<p>Ability list.</p>
        :rtype: list of ModelCapability
        """
        return self._CapabilitySet

    @CapabilitySet.setter
    def CapabilitySet(self, CapabilitySet):
        self._CapabilitySet = CapabilitySet

    @property
    def TotalCount(self):
        r"""<p>Total number of eligible capacities.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("CapabilitySet") is not None:
            self._CapabilitySet = []
            for item in params.get("CapabilitySet"):
                obj = ModelCapability()
                obj._deserialize(item)
                self._CapabilitySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeModelEndpointListRequest(AbstractModel):
    r"""DescribeModelEndpointList request structure.

    """

    def __init__(self):
        r"""
        :param _Offset: <p>Offset, starts from 0. Default value: 0.</p>
        :type Offset: int
        :param _Limit: <p>Number of results per page. Default value: 20. Maximum value: 100.</p>
        :type Limit: int
        :param _Filters: <p>Filter criteria list. Supported filter fields: Status (status, parameter value ACTIVE/INACTIVE), ChargeType (billing mode, parameter value FREE/TOKEN), RequestSource (create source, parameter value MC/GW), ModelName (model name), ModelId (model ID), PaymentEnabled (whether postpaid mode is enabled, parameter value true/false).</p>
        :type Filters: list of RequestFilter
        :param _Sorts: <p>List of sorting conditions. Supported sorting fields: CreatedTime, UpdatedTime. The default sorting rule is used when not specified.</p>
        :type Sorts: list of RequestSort
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._Sorts = None

    @property
    def Offset(self):
        r"""<p>Offset, starts from 0. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Number of results per page. Default value: 20. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>Filter criteria list. Supported filter fields: Status (status, parameter value ACTIVE/INACTIVE), ChargeType (billing mode, parameter value FREE/TOKEN), RequestSource (create source, parameter value MC/GW), ModelName (model name), ModelId (model ID), PaymentEnabled (whether postpaid mode is enabled, parameter value true/false).</p>
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""<p>List of sorting conditions. Supported sorting fields: CreatedTime, UpdatedTime. The default sorting rule is used when not specified.</p>
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelEndpointListResponse(AbstractModel):
    r"""DescribeModelEndpointList response structure.

    """

    def __init__(self):
        r"""
        :param _ModelEndpointSet: <p>Model access point list.</p>
        :type ModelEndpointSet: list of ModelEndpointView
        :param _TotalCount: <p>Total number of qualified instances.</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ModelEndpointSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ModelEndpointSet(self):
        r"""<p>Model access point list.</p>
        :rtype: list of ModelEndpointView
        """
        return self._ModelEndpointSet

    @ModelEndpointSet.setter
    def ModelEndpointSet(self, ModelEndpointSet):
        self._ModelEndpointSet = ModelEndpointSet

    @property
    def TotalCount(self):
        r"""<p>Total number of qualified instances.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ModelEndpointSet") is not None:
            self._ModelEndpointSet = []
            for item in params.get("ModelEndpointSet"):
                obj = ModelEndpointView()
                obj._deserialize(item)
                self._ModelEndpointSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeModelListRequest(AbstractModel):
    r"""DescribeModelList request structure.

    """

    def __init__(self):
        r"""
        :param _ModelIds: <p>Model ID list. Supports up to 10, duplicates not supported.</p>
        :type ModelIds: list of str
        :param _ModelNames: <p>Model name list. A maximum of 10, duplicates not supported.</p>
        :type ModelNames: list of str
        :param _ModelTypes: <p>Model type list, filter models of the specified type. A maximum of 10, no support for duplicates. Values: Text, Vision, Multimodal, Speech, Embedding.</p>
        :type ModelTypes: list of str
        :param _Tags: <p>Model tag</p>
        :type Tags: list of str
        :param _Limit: <p>Number of returned results. Default value: 20. Maximum value: 100.</p>
        :type Limit: int
        :param _Offset: <p>Offset. Default value: 0.</p>
        :type Offset: int
        """
        self._ModelIds = None
        self._ModelNames = None
        self._ModelTypes = None
        self._Tags = None
        self._Limit = None
        self._Offset = None

    @property
    def ModelIds(self):
        r"""<p>Model ID list. Supports up to 10, duplicates not supported.</p>
        :rtype: list of str
        """
        return self._ModelIds

    @ModelIds.setter
    def ModelIds(self, ModelIds):
        self._ModelIds = ModelIds

    @property
    def ModelNames(self):
        r"""<p>Model name list. A maximum of 10, duplicates not supported.</p>
        :rtype: list of str
        """
        return self._ModelNames

    @ModelNames.setter
    def ModelNames(self, ModelNames):
        self._ModelNames = ModelNames

    @property
    def ModelTypes(self):
        r"""<p>Model type list, filter models of the specified type. A maximum of 10, no support for duplicates. Values: Text, Vision, Multimodal, Speech, Embedding.</p>
        :rtype: list of str
        """
        return self._ModelTypes

    @ModelTypes.setter
    def ModelTypes(self, ModelTypes):
        self._ModelTypes = ModelTypes

    @property
    def Tags(self):
        r"""<p>Model tag</p>
        :rtype: list of str
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Limit(self):
        r"""<p>Number of returned results. Default value: 20. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>Offset. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._ModelIds = params.get("ModelIds")
        self._ModelNames = params.get("ModelNames")
        self._ModelTypes = params.get("ModelTypes")
        self._Tags = params.get("Tags")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelListResponse(AbstractModel):
    r"""DescribeModelList response structure.

    """

    def __init__(self):
        r"""
        :param _ModelSet: <p>Model list.</p>
        :type ModelSet: list of Model
        :param _TotalCount: <p>Total number of eligible models.</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ModelSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ModelSet(self):
        r"""<p>Model list.</p>
        :rtype: list of Model
        """
        return self._ModelSet

    @ModelSet.setter
    def ModelSet(self, ModelSet):
        self._ModelSet = ModelSet

    @property
    def TotalCount(self):
        r"""<p>Total number of eligible models.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ModelSet") is not None:
            self._ModelSet = []
            for item in params.get("ModelSet"):
                obj = Model()
                obj._deserialize(item)
                self._ModelSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeModelQuotaRequest(AbstractModel):
    r"""DescribeModelQuota request structure.

    """

    def __init__(self):
        r"""
        :param _ModelId: <p>Model ID. You can obtain it through DescribeModelList.</p>
        :type ModelId: str
        """
        self._ModelId = None

    @property
    def ModelId(self):
        r"""<p>Model ID. You can obtain it through DescribeModelList.</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId


    def _deserialize(self, params):
        self._ModelId = params.get("ModelId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelQuotaResponse(AbstractModel):
    r"""DescribeModelQuota response structure.

    """

    def __init__(self):
        r"""
        :param _ModelId: <p>Model ID.</p>
        :type ModelId: str
        :param _TPMLimit: <p>TPM limit (Tokens Per Minute). This field will not be returned if the model has no quota configured.</p>
        :type TPMLimit: int
        :param _RPMLimit: <p>RPM limit (Request Per Minute). This field will not be returned if the model has no quota configured.</p>
        :type RPMLimit: int
        :param _TPMInputQuotaLimit: <p>TPM assurance package input quota</p>
        :type TPMInputQuotaLimit: int
        :param _TPMOutputQuotaLimit: <p>TPM assurance package output quota</p>
        :type TPMOutputQuotaLimit: int
        :param _TPMInputReserveLimit: <p>TPM reserved input quota</p>
        :type TPMInputReserveLimit: int
        :param _TPMOutputReserveLimit: <p>TPM reservation output quota</p>
        :type TPMOutputReserveLimit: int
        :param _TPMInputReservePostPaidLimit: <p>TPM reservation postpaid input quota</p>
        :type TPMInputReservePostPaidLimit: int
        :param _TPMOutputReservePostPaidLimit: <p>TPM reservation postpaid output quota</p>
        :type TPMOutputReservePostPaidLimit: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ModelId = None
        self._TPMLimit = None
        self._RPMLimit = None
        self._TPMInputQuotaLimit = None
        self._TPMOutputQuotaLimit = None
        self._TPMInputReserveLimit = None
        self._TPMOutputReserveLimit = None
        self._TPMInputReservePostPaidLimit = None
        self._TPMOutputReservePostPaidLimit = None
        self._RequestId = None

    @property
    def ModelId(self):
        r"""<p>Model ID.</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def TPMLimit(self):
        r"""<p>TPM limit (Tokens Per Minute). This field will not be returned if the model has no quota configured.</p>
        :rtype: int
        """
        return self._TPMLimit

    @TPMLimit.setter
    def TPMLimit(self, TPMLimit):
        self._TPMLimit = TPMLimit

    @property
    def RPMLimit(self):
        r"""<p>RPM limit (Request Per Minute). This field will not be returned if the model has no quota configured.</p>
        :rtype: int
        """
        return self._RPMLimit

    @RPMLimit.setter
    def RPMLimit(self, RPMLimit):
        self._RPMLimit = RPMLimit

    @property
    def TPMInputQuotaLimit(self):
        r"""<p>TPM assurance package input quota</p>
        :rtype: int
        """
        return self._TPMInputQuotaLimit

    @TPMInputQuotaLimit.setter
    def TPMInputQuotaLimit(self, TPMInputQuotaLimit):
        self._TPMInputQuotaLimit = TPMInputQuotaLimit

    @property
    def TPMOutputQuotaLimit(self):
        r"""<p>TPM assurance package output quota</p>
        :rtype: int
        """
        return self._TPMOutputQuotaLimit

    @TPMOutputQuotaLimit.setter
    def TPMOutputQuotaLimit(self, TPMOutputQuotaLimit):
        self._TPMOutputQuotaLimit = TPMOutputQuotaLimit

    @property
    def TPMInputReserveLimit(self):
        r"""<p>TPM reserved input quota</p>
        :rtype: int
        """
        return self._TPMInputReserveLimit

    @TPMInputReserveLimit.setter
    def TPMInputReserveLimit(self, TPMInputReserveLimit):
        self._TPMInputReserveLimit = TPMInputReserveLimit

    @property
    def TPMOutputReserveLimit(self):
        r"""<p>TPM reservation output quota</p>
        :rtype: int
        """
        return self._TPMOutputReserveLimit

    @TPMOutputReserveLimit.setter
    def TPMOutputReserveLimit(self, TPMOutputReserveLimit):
        self._TPMOutputReserveLimit = TPMOutputReserveLimit

    @property
    def TPMInputReservePostPaidLimit(self):
        r"""<p>TPM reservation postpaid input quota</p>
        :rtype: int
        """
        return self._TPMInputReservePostPaidLimit

    @TPMInputReservePostPaidLimit.setter
    def TPMInputReservePostPaidLimit(self, TPMInputReservePostPaidLimit):
        self._TPMInputReservePostPaidLimit = TPMInputReservePostPaidLimit

    @property
    def TPMOutputReservePostPaidLimit(self):
        r"""<p>TPM reservation postpaid output quota</p>
        :rtype: int
        """
        return self._TPMOutputReservePostPaidLimit

    @TPMOutputReservePostPaidLimit.setter
    def TPMOutputReservePostPaidLimit(self, TPMOutputReservePostPaidLimit):
        self._TPMOutputReservePostPaidLimit = TPMOutputReservePostPaidLimit

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ModelId = params.get("ModelId")
        self._TPMLimit = params.get("TPMLimit")
        self._RPMLimit = params.get("RPMLimit")
        self._TPMInputQuotaLimit = params.get("TPMInputQuotaLimit")
        self._TPMOutputQuotaLimit = params.get("TPMOutputQuotaLimit")
        self._TPMInputReserveLimit = params.get("TPMInputReserveLimit")
        self._TPMOutputReserveLimit = params.get("TPMOutputReserveLimit")
        self._TPMInputReservePostPaidLimit = params.get("TPMInputReservePostPaidLimit")
        self._TPMOutputReservePostPaidLimit = params.get("TPMOutputReservePostPaidLimit")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeyListRequest(AbstractModel):
    r"""DescribeTokenPlanApiKeyList request structure.

    """

    def __init__(self):
        r"""
        :param _TeamId: Package ID. You can obtain it through the DescribeTokenPlanList API.
        :type TeamId: str
        :param _Offset: Offset of paginated query. Default value: 0.
        :type Offset: int
        :param _Limit: Number of results returned by paging query. Default value: 20. Maximum value: 100.
        :type Limit: int
        :param _Filters: Paginate the list of query filter criteria. Supported filter fields: ApiKeyId (API Key ID), Name (API Key name), Status (whether the API Key is available), StopReason (reason for disabling the API Key), UseStatus (API Key user-side switch).
        :type Filters: list of RequestFilter
        :param _Sorts: Paginate the list of sorting criteria. Supported sorting fields: CreatedAt (creation time) and UpdatedAt (update time). By default, results are sorted by CreatedAt in descending order.
        :type Sorts: list of RequestSort
        """
        self._TeamId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._Sorts = None

    @property
    def TeamId(self):
        r"""Package ID. You can obtain it through the DescribeTokenPlanList API.
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def Offset(self):
        r"""Offset of paginated query. Default value: 0.
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""Number of results returned by paging query. Default value: 20. Maximum value: 100.
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""Paginate the list of query filter criteria. Supported filter fields: ApiKeyId (API Key ID), Name (API Key name), Status (whether the API Key is available), StopReason (reason for disabling the API Key), UseStatus (API Key user-side switch).
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""Paginate the list of sorting criteria. Supported sorting fields: CreatedAt (creation time) and UpdatedAt (update time). By default, results are sorted by CreatedAt in descending order.
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeyListResponse(AbstractModel):
    r"""DescribeTokenPlanApiKeyList response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeySet: API Key list.
        :type ApiKeySet: list of TokenPlanApiKeyListItem
        :param _TotalCount: Total number of API Keys.
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKeySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ApiKeySet(self):
        r"""API Key list.
        :rtype: list of TokenPlanApiKeyListItem
        """
        return self._ApiKeySet

    @ApiKeySet.setter
    def ApiKeySet(self, ApiKeySet):
        self._ApiKeySet = ApiKeySet

    @property
    def TotalCount(self):
        r"""Total number of API Keys.
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApiKeySet") is not None:
            self._ApiKeySet = []
            for item in params.get("ApiKeySet"):
                obj = TokenPlanApiKeyListItem()
                obj._deserialize(item)
                self._ApiKeySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeyRequest(AbstractModel):
    r"""DescribeTokenPlanApiKey request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeyResponse(AbstractModel):
    r"""DescribeTokenPlanApiKey response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKey: API Key details.
        :type ApiKey: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanApiKeyInfo`
        :param _Balance: API Key limit and usage information.
        :type Balance: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKey = None
        self._Balance = None
        self._RequestId = None

    @property
    def ApiKey(self):
        r"""API Key details.
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanApiKeyInfo`
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Balance(self):
        r"""API Key limit and usage information.
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        """
        return self._Balance

    @Balance.setter
    def Balance(self, Balance):
        self._Balance = Balance

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApiKey") is not None:
            self._ApiKey = TokenPlanApiKeyInfo()
            self._ApiKey._deserialize(params.get("ApiKey"))
        if params.get("Balance") is not None:
            self._Balance = SubPackageBalance()
            self._Balance._deserialize(params.get("Balance"))
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeySecretRequest(AbstractModel):
    r"""DescribeTokenPlanApiKeySecret request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeySecretResponse(AbstractModel):
    r"""DescribeTokenPlanApiKeySecret response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: APIKey ID.
        :type ApiKeyId: str
        :param _ApiKey: APIKey key value (plaintext). Keep it safe.
        :type ApiKey: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._ApiKey = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""APIKey ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""APIKey key value (plaintext). Keep it safe.
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeyUsageDetailRequest(AbstractModel):
    r"""DescribeTokenPlanApiKeyUsageDetail request structure.

    """


class DescribeTokenPlanApiKeyUsageDetailResponse(AbstractModel):
    r"""DescribeTokenPlanApiKeyUsageDetail response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanListRequest(AbstractModel):
    r"""DescribeTokenPlanList request structure.

    """

    def __init__(self):
        r"""
        :param _Offset: Offset of paginated query. Default value: 0.
        :type Offset: int
        :param _Limit: Number of results returned by paging query. Default value: 20. Maximum value: 100.
        :type Limit: int
        :param _Filters: Paginate the query filter criteria list. Supported filter fields: TeamId (Package ID), Name (package name), StopReason (disable reason), ProductType (package type).
        :type Filters: list of RequestFilter
        :param _Sorts: List of sorting criteria. Supported sorting fields: CreatedAt (creation time) and UpdatedAt (update time). By default, results are sorted by CreatedAt in descending order.
        :type Sorts: list of RequestSort
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._Sorts = None

    @property
    def Offset(self):
        r"""Offset of paginated query. Default value: 0.
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""Number of results returned by paging query. Default value: 20. Maximum value: 100.
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""Paginate the query filter criteria list. Supported filter fields: TeamId (Package ID), Name (package name), StopReason (disable reason), ProductType (package type).
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""List of sorting criteria. Supported sorting fields: CreatedAt (creation time) and UpdatedAt (update time). By default, results are sorted by CreatedAt in descending order.
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanListResponse(AbstractModel):
    r"""DescribeTokenPlanList response structure.

    """

    def __init__(self):
        r"""
        :param _TokenPlanSet: List of package options.
        :type TokenPlanSet: list of TokenPlanListItem
        :param _TotalCount: Total number of packages.
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TokenPlanSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def TokenPlanSet(self):
        r"""List of package options.
        :rtype: list of TokenPlanListItem
        """
        return self._TokenPlanSet

    @TokenPlanSet.setter
    def TokenPlanSet(self, TokenPlanSet):
        self._TokenPlanSet = TokenPlanSet

    @property
    def TotalCount(self):
        r"""Total number of packages.
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("TokenPlanSet") is not None:
            self._TokenPlanSet = []
            for item in params.get("TokenPlanSet"):
                obj = TokenPlanListItem()
                obj._deserialize(item)
                self._TokenPlanSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanPersonalPackageRequest(AbstractModel):
    r"""DescribeTokenPlanPersonalPackage request structure.

    """

    def __init__(self):
        r"""
        :param _ProductType: <p>Product type. Parameter values: personal (personal edition), personal-hunyuan (personal edition Hunyuan).</p>
        :type ProductType: str
        """
        self._ProductType = None

    @property
    def ProductType(self):
        r"""<p>Product type. Parameter values: personal (personal edition), personal-hunyuan (personal edition Hunyuan).</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType


    def _deserialize(self, params):
        self._ProductType = params.get("ProductType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanPersonalPackageResponse(AbstractModel):
    r"""DescribeTokenPlanPersonalPackage response structure.

    """

    def __init__(self):
        r"""
        :param _ProductType: <p>Product type.</p>
        :type ProductType: str
        :param _PackageStatus: <p>Package status. Valid values: active, processing, failed, isolated, destroyed, used_up, stopped, unpurchased.</p>
        :type PackageStatus: str
        :param _ResourceId: <p>Billing resource ID</p>
        :type ResourceId: str
        :param _TotalCredits: <p>Total quota.</p>
        :type TotalCredits: str
        :param _TotalUsed: <p>Used quota.</p>
        :type TotalUsed: str
        :param _CycleCredits: <p>Single period limit.</p>
        :type CycleCredits: str
        :param _TotalCycles: <p>Total number of periods.</p>
        :type TotalCycles: int
        :param _CurrentCycle: <p>Serial number in the current cycle.</p>
        :type CurrentCycle: int
        :param _RemainCycles: <p>Remaining cycles.</p>
        :type RemainCycles: int
        :param _StartTime: <p>Package activation time in ISO 8601 format.</p>
        :type StartTime: str
        :param _ExpireTime: <p>Package expiration time in ISO 8601 format.</p>
        :type ExpireTime: str
        :param _PeriodEndDate: <p>Expiration date in the current cycle, in ISO 8601 format.</p>
        :type PeriodEndDate: str
        :param _AutoRenewFlag: <p>Auto-renewal flag. Value: 0 (not enabled), 1 (enabled).</p>
        :type AutoRenewFlag: int
        :param _OutputToken: <p>Number of output tokens</p><p>Unit: tokens</p>
        :type OutputToken: int
        :param _InputToken: <p>Number of input tokens</p><p>Unit: token</p>
        :type InputToken: int
        :param _CacheToken: <p>Cache hit token count</p><p>Unit: token</p>
        :type CacheToken: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ProductType = None
        self._PackageStatus = None
        self._ResourceId = None
        self._TotalCredits = None
        self._TotalUsed = None
        self._CycleCredits = None
        self._TotalCycles = None
        self._CurrentCycle = None
        self._RemainCycles = None
        self._StartTime = None
        self._ExpireTime = None
        self._PeriodEndDate = None
        self._AutoRenewFlag = None
        self._OutputToken = None
        self._InputToken = None
        self._CacheToken = None
        self._RequestId = None

    @property
    def ProductType(self):
        r"""<p>Product type.</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def PackageStatus(self):
        r"""<p>Package status. Valid values: active, processing, failed, isolated, destroyed, used_up, stopped, unpurchased.</p>
        :rtype: str
        """
        return self._PackageStatus

    @PackageStatus.setter
    def PackageStatus(self, PackageStatus):
        self._PackageStatus = PackageStatus

    @property
    def ResourceId(self):
        r"""<p>Billing resource ID</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def TotalCredits(self):
        r"""<p>Total quota.</p>
        :rtype: str
        """
        return self._TotalCredits

    @TotalCredits.setter
    def TotalCredits(self, TotalCredits):
        self._TotalCredits = TotalCredits

    @property
    def TotalUsed(self):
        r"""<p>Used quota.</p>
        :rtype: str
        """
        return self._TotalUsed

    @TotalUsed.setter
    def TotalUsed(self, TotalUsed):
        self._TotalUsed = TotalUsed

    @property
    def CycleCredits(self):
        r"""<p>Single period limit.</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def TotalCycles(self):
        r"""<p>Total number of periods.</p>
        :rtype: int
        """
        return self._TotalCycles

    @TotalCycles.setter
    def TotalCycles(self, TotalCycles):
        self._TotalCycles = TotalCycles

    @property
    def CurrentCycle(self):
        r"""<p>Serial number in the current cycle.</p>
        :rtype: int
        """
        return self._CurrentCycle

    @CurrentCycle.setter
    def CurrentCycle(self, CurrentCycle):
        self._CurrentCycle = CurrentCycle

    @property
    def RemainCycles(self):
        r"""<p>Remaining cycles.</p>
        :rtype: int
        """
        return self._RemainCycles

    @RemainCycles.setter
    def RemainCycles(self, RemainCycles):
        self._RemainCycles = RemainCycles

    @property
    def StartTime(self):
        r"""<p>Package activation time in ISO 8601 format.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ExpireTime(self):
        r"""<p>Package expiration time in ISO 8601 format.</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def PeriodEndDate(self):
        r"""<p>Expiration date in the current cycle, in ISO 8601 format.</p>
        :rtype: str
        """
        return self._PeriodEndDate

    @PeriodEndDate.setter
    def PeriodEndDate(self, PeriodEndDate):
        self._PeriodEndDate = PeriodEndDate

    @property
    def AutoRenewFlag(self):
        r"""<p>Auto-renewal flag. Value: 0 (not enabled), 1 (enabled).</p>
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def OutputToken(self):
        r"""<p>Number of output tokens</p><p>Unit: tokens</p>
        :rtype: int
        """
        return self._OutputToken

    @OutputToken.setter
    def OutputToken(self, OutputToken):
        self._OutputToken = OutputToken

    @property
    def InputToken(self):
        r"""<p>Number of input tokens</p><p>Unit: token</p>
        :rtype: int
        """
        return self._InputToken

    @InputToken.setter
    def InputToken(self, InputToken):
        self._InputToken = InputToken

    @property
    def CacheToken(self):
        r"""<p>Cache hit token count</p><p>Unit: token</p>
        :rtype: int
        """
        return self._CacheToken

    @CacheToken.setter
    def CacheToken(self, CacheToken):
        self._CacheToken = CacheToken

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ProductType = params.get("ProductType")
        self._PackageStatus = params.get("PackageStatus")
        self._ResourceId = params.get("ResourceId")
        self._TotalCredits = params.get("TotalCredits")
        self._TotalUsed = params.get("TotalUsed")
        self._CycleCredits = params.get("CycleCredits")
        self._TotalCycles = params.get("TotalCycles")
        self._CurrentCycle = params.get("CurrentCycle")
        self._RemainCycles = params.get("RemainCycles")
        self._StartTime = params.get("StartTime")
        self._ExpireTime = params.get("ExpireTime")
        self._PeriodEndDate = params.get("PeriodEndDate")
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        self._OutputToken = params.get("OutputToken")
        self._InputToken = params.get("InputToken")
        self._CacheToken = params.get("CacheToken")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanRequest(AbstractModel):
    r"""DescribeTokenPlan request structure.

    """

    def __init__(self):
        r"""
        :param _TeamId: Package ID. You can obtain it through the DescribeTokenPlanList API.
        :type TeamId: str
        """
        self._TeamId = None

    @property
    def TeamId(self):
        r"""Package ID. You can obtain it through the DescribeTokenPlanList API.
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanResponse(AbstractModel):
    r"""DescribeTokenPlan response structure.

    """

    def __init__(self):
        r"""
        :param _TeamId: Package ID
        :type TeamId: str
        :param _Name: Package name.
        :type Name: str
        :param _AppId: Root account APP ID.
        :type AppId: str
        :param _Uin: Main account UIN.
        :type Uin: str
        :param _Status: Status. Valid values: enable, disable.
        :type Status: str
        :param _StopReason: Disablement reason. Value: NORMAL, ISOLATED, FROZEN, EXHAUSTED, DESTROYED.
        :type StopReason: str
        :param _ApiKeyMax: Maximum number of API Keys that can be created.
        :type ApiKeyMax: int
        :param _PrepayResourceID: Cloud billing prepaid resource package ID.
        :type PrepayResourceID: str
        :param _Creator: Creator. Packages created by a sub-account show the sub-account UIN.
        :type Creator: str
        :param _CreatedAt: Creation time.
        :type CreatedAt: str
        :param _UpdatedAt: Update time.
        :type UpdatedAt: str
        :param _PackageInfo: Basic information of the package.
        :type PackageInfo: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        :param _AutoRenewFlag: Auto-renewal flag. Value: 0 (manual renewal), 1 (auto renewal), 2 (no automatic renewal). It is not returned if not bound to a prepaid resource.
        :type AutoRenewFlag: int
        :param _ApiKeyCount: Current number of created API Keys.
        :type ApiKeyCount: int
        :param _TokenSummary: Token usage details in the current cycle
        :type TokenSummary: :class:`tencentcloud.tokenhub.v20260322.models.TokenSummary`
        :param _ProductType: Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package)
        :type ProductType: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TeamId = None
        self._Name = None
        self._AppId = None
        self._Uin = None
        self._Status = None
        self._StopReason = None
        self._ApiKeyMax = None
        self._PrepayResourceID = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._PackageInfo = None
        self._AutoRenewFlag = None
        self._ApiKeyCount = None
        self._TokenSummary = None
        self._ProductType = None
        self._RequestId = None

    @property
    def TeamId(self):
        r"""Package ID
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def Name(self):
        r"""Package name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AppId(self):
        r"""Root account APP ID.
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""Main account UIN.
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def Status(self):
        r"""Status. Valid values: enable, disable.
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""Disablement reason. Value: NORMAL, ISOLATED, FROZEN, EXHAUSTED, DESTROYED.
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def ApiKeyMax(self):
        r"""Maximum number of API Keys that can be created.
        :rtype: int
        """
        return self._ApiKeyMax

    @ApiKeyMax.setter
    def ApiKeyMax(self, ApiKeyMax):
        self._ApiKeyMax = ApiKeyMax

    @property
    def PrepayResourceID(self):
        r"""Cloud billing prepaid resource package ID.
        :rtype: str
        """
        return self._PrepayResourceID

    @PrepayResourceID.setter
    def PrepayResourceID(self, PrepayResourceID):
        self._PrepayResourceID = PrepayResourceID

    @property
    def Creator(self):
        r"""Creator. Packages created by a sub-account show the sub-account UIN.
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""Creation time.
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""Update time.
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def PackageInfo(self):
        r"""Basic information of the package.
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        """
        return self._PackageInfo

    @PackageInfo.setter
    def PackageInfo(self, PackageInfo):
        self._PackageInfo = PackageInfo

    @property
    def AutoRenewFlag(self):
        r"""Auto-renewal flag. Value: 0 (manual renewal), 1 (auto renewal), 2 (no automatic renewal). It is not returned if not bound to a prepaid resource.
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def ApiKeyCount(self):
        r"""Current number of created API Keys.
        :rtype: int
        """
        return self._ApiKeyCount

    @ApiKeyCount.setter
    def ApiKeyCount(self, ApiKeyCount):
        self._ApiKeyCount = ApiKeyCount

    @property
    def TokenSummary(self):
        r"""Token usage details in the current cycle
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenSummary`
        """
        return self._TokenSummary

    @TokenSummary.setter
    def TokenSummary(self, TokenSummary):
        self._TokenSummary = TokenSummary

    @property
    def ProductType(self):
        r"""Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package)
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._Name = params.get("Name")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._ApiKeyMax = params.get("ApiKeyMax")
        self._PrepayResourceID = params.get("PrepayResourceID")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        if params.get("PackageInfo") is not None:
            self._PackageInfo = TokenPlanPackageInfo()
            self._PackageInfo._deserialize(params.get("PackageInfo"))
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        self._ApiKeyCount = params.get("ApiKeyCount")
        if params.get("TokenSummary") is not None:
            self._TokenSummary = TokenSummary()
            self._TokenSummary._deserialize(params.get("TokenSummary"))
        self._ProductType = params.get("ProductType")
        self._RequestId = params.get("RequestId")


class DescribeUsageRankListRequest(AbstractModel):
    r"""DescribeUsageRankList request structure.

    """

    def __init__(self):
        r"""
        :param _Dimension: <p>Statistical dimension. Values: apikey (statistics by APIKey), endpoint (statistics by access point), model (statistics by model).</p>
        :type Dimension: str
        :param _StartTime: <p>Start time (inclusive interval), in RFC3339 format.</p>
        :type StartTime: str
        :param _EndTime: <p>End time (open interval) in RFC3339 format. The maximum span from StartTime is 90 days.</p>
        :type EndTime: str
        :param _MetricType: <p>Metric family switch field.</p><ul><li>tokens (default): Token consumption (statistics=sum), supports Dimension = apikey/endpoint/model</li><li>search: Online search call count (statistics=sum), only supports Dimension = model</li><li>apikey_usage: APIKey anchored usage statistics (unfolded by model or access point under an APIKey) (statistics=sum), supports Dimension = endpoint/model</li><li>Other values return InvalidParameter.</li></ul>
        :type MetricType: str
        :param _Anchor: <p>Anchor object, used to narrow down the statistical scope "within which specific object". Required when MetricType is apikey_usage.<br>For whether/how to use Anchor for each MetricType, see the MetricType field description.</p>
        :type Anchor: str
        :param _Target: <p>Dimension filtering value. An empty string indicates querying all objects; a non-empty string indicates querying only the specified single object (for example, a designated APIKey ID). Maximum 256 characters.</p>
        :type Target: str
        :param _Period: <p>Statistical granularity (seconds). Value: 60, 300, 3600, 86400. Must not be less than the lower limit corresponding to the span: span ≤ 1 day → 60; 1–5 days → 300; 5–10 days → 3600; &gt; 10 days → 86400. Used only when ShowAll=false.</p>
        :type Period: int
        :param _Offset: <p>Pagination starting point, starting from 0, default 0. Ignore timing when ShowAll=true. Page size fixed as 10.</p>
        :type Offset: int
        :param _ShowAll: <p>Whether to return full result.</p><ul><li>false (default): Return TopList in pages by Offset (10 items per page). Each object contains <br>Series time series points for drawing curves.</li><li>true: Ignore Offset and return the full object list without Series (CSV export scenario).</li></ul>
        :type ShowAll: bool
        :param _SortKey: <p>Sorting index key (selectable). For specific values, see MetricKeys in the response. If empty, sort in descending order by <code>MetricKeys[0]</code> (TotalToken for tokens/apikey_usage family, SearchRequestCount for search family). Illegal value returns InvalidParameter.</p>
        :type SortKey: str
        """
        self._Dimension = None
        self._StartTime = None
        self._EndTime = None
        self._MetricType = None
        self._Anchor = None
        self._Target = None
        self._Period = None
        self._Offset = None
        self._ShowAll = None
        self._SortKey = None

    @property
    def Dimension(self):
        r"""<p>Statistical dimension. Values: apikey (statistics by APIKey), endpoint (statistics by access point), model (statistics by model).</p>
        :rtype: str
        """
        return self._Dimension

    @Dimension.setter
    def Dimension(self, Dimension):
        self._Dimension = Dimension

    @property
    def StartTime(self):
        r"""<p>Start time (inclusive interval), in RFC3339 format.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time (open interval) in RFC3339 format. The maximum span from StartTime is 90 days.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def MetricType(self):
        r"""<p>Metric family switch field.</p><ul><li>tokens (default): Token consumption (statistics=sum), supports Dimension = apikey/endpoint/model</li><li>search: Online search call count (statistics=sum), only supports Dimension = model</li><li>apikey_usage: APIKey anchored usage statistics (unfolded by model or access point under an APIKey) (statistics=sum), supports Dimension = endpoint/model</li><li>Other values return InvalidParameter.</li></ul>
        :rtype: str
        """
        return self._MetricType

    @MetricType.setter
    def MetricType(self, MetricType):
        self._MetricType = MetricType

    @property
    def Anchor(self):
        r"""<p>Anchor object, used to narrow down the statistical scope "within which specific object". Required when MetricType is apikey_usage.<br>For whether/how to use Anchor for each MetricType, see the MetricType field description.</p>
        :rtype: str
        """
        return self._Anchor

    @Anchor.setter
    def Anchor(self, Anchor):
        self._Anchor = Anchor

    @property
    def Target(self):
        r"""<p>Dimension filtering value. An empty string indicates querying all objects; a non-empty string indicates querying only the specified single object (for example, a designated APIKey ID). Maximum 256 characters.</p>
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def Period(self):
        r"""<p>Statistical granularity (seconds). Value: 60, 300, 3600, 86400. Must not be less than the lower limit corresponding to the span: span ≤ 1 day → 60; 1–5 days → 300; 5–10 days → 3600; &gt; 10 days → 86400. Used only when ShowAll=false.</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def Offset(self):
        r"""<p>Pagination starting point, starting from 0, default 0. Ignore timing when ShowAll=true. Page size fixed as 10.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def ShowAll(self):
        r"""<p>Whether to return full result.</p><ul><li>false (default): Return TopList in pages by Offset (10 items per page). Each object contains <br>Series time series points for drawing curves.</li><li>true: Ignore Offset and return the full object list without Series (CSV export scenario).</li></ul>
        :rtype: bool
        """
        return self._ShowAll

    @ShowAll.setter
    def ShowAll(self, ShowAll):
        self._ShowAll = ShowAll

    @property
    def SortKey(self):
        r"""<p>Sorting index key (selectable). For specific values, see MetricKeys in the response. If empty, sort in descending order by <code>MetricKeys[0]</code> (TotalToken for tokens/apikey_usage family, SearchRequestCount for search family). Illegal value returns InvalidParameter.</p>
        :rtype: str
        """
        return self._SortKey

    @SortKey.setter
    def SortKey(self, SortKey):
        self._SortKey = SortKey


    def _deserialize(self, params):
        self._Dimension = params.get("Dimension")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._MetricType = params.get("MetricType")
        self._Anchor = params.get("Anchor")
        self._Target = params.get("Target")
        self._Period = params.get("Period")
        self._Offset = params.get("Offset")
        self._ShowAll = params.get("ShowAll")
        self._SortKey = params.get("SortKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeUsageRankListResponse(AbstractModel):
    r"""DescribeUsageRankList response structure.

    """

    def __init__(self):
        r"""
        :param _Dimension: <p>Statistical dimension of the backfill request.</p>
        :type Dimension: str
        :param _MetricType: <p>Metrics family of the backfill request: The value is the same as the input parameter MetricType (tokens / search / apikey_usage)</p><p>Enumeration values:</p><ul><li>tokens: tokens</li></ul>
        :type MetricType: str
        :param _MetricKeys: <p>List of metric keys actually included in Stats / Series / PageStats / TotalStats in this response, case-sensitive by MetricType:<br>tokens=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken]<br>search=[SearchRequestCount,SearchCount]<br>apikey_usage=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken, RequestCount, RequestFailCount]</p>
        :type MetricKeys: list of str
        :param _ViewName: <p>View (data source)</p>
        :type ViewName: str
        :param _Period: <p>Statistical granularity (in seconds) of the backfill request. It is 0 when ShowAll=true.</p>
        :type Period: int
        :param _StartTime: <p>Backfill the start time of the request.</p>
        :type StartTime: str
        :param _EndTime: <p>End time of the backfill request.</p>
        :type EndTime: str
        :param _Total: <p>Total number of objects.</p>
        :type Total: int
        :param _Offset: <p>Backfill the pagination starting point of the request. It is 0 when ShowAll=true.</p>
        :type Offset: int
        :param _Limit: <p>Page size. It is always 10. When ShowAll=true, it is Total.</p>
        :type Limit: int
        :param _Timestamps: <p>Timestamp sequence corresponding to the Series array (Unix seconds). Empty array when ShowAll=true.</p>
        :type Timestamps: list of int
        :param _TopList: <p>Object ranking list, sorted by SortKey in descending order. When ShowAll=false, it shows 10 objects on the current page (including Series); when ShowAll=true, it shows all objects (excluding Series, for CSV export).</p>
        :type TopList: list of UsageRankItem
        :param _PageStats: <p>Pagination statistics result</p>
        :type PageStats: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        :param _TotalStats: <p>Total statistics result</p>
        :type TotalStats: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        :param _SortKey: <p>Sorting index key</p>
        :type SortKey: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Dimension = None
        self._MetricType = None
        self._MetricKeys = None
        self._ViewName = None
        self._Period = None
        self._StartTime = None
        self._EndTime = None
        self._Total = None
        self._Offset = None
        self._Limit = None
        self._Timestamps = None
        self._TopList = None
        self._PageStats = None
        self._TotalStats = None
        self._SortKey = None
        self._RequestId = None

    @property
    def Dimension(self):
        r"""<p>Statistical dimension of the backfill request.</p>
        :rtype: str
        """
        return self._Dimension

    @Dimension.setter
    def Dimension(self, Dimension):
        self._Dimension = Dimension

    @property
    def MetricType(self):
        r"""<p>Metrics family of the backfill request: The value is the same as the input parameter MetricType (tokens / search / apikey_usage)</p><p>Enumeration values:</p><ul><li>tokens: tokens</li></ul>
        :rtype: str
        """
        return self._MetricType

    @MetricType.setter
    def MetricType(self, MetricType):
        self._MetricType = MetricType

    @property
    def MetricKeys(self):
        r"""<p>List of metric keys actually included in Stats / Series / PageStats / TotalStats in this response, case-sensitive by MetricType:<br>tokens=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken]<br>search=[SearchRequestCount,SearchCount]<br>apikey_usage=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken, RequestCount, RequestFailCount]</p>
        :rtype: list of str
        """
        return self._MetricKeys

    @MetricKeys.setter
    def MetricKeys(self, MetricKeys):
        self._MetricKeys = MetricKeys

    @property
    def ViewName(self):
        r"""<p>View (data source)</p>
        :rtype: str
        """
        return self._ViewName

    @ViewName.setter
    def ViewName(self, ViewName):
        self._ViewName = ViewName

    @property
    def Period(self):
        r"""<p>Statistical granularity (in seconds) of the backfill request. It is 0 when ShowAll=true.</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def StartTime(self):
        r"""<p>Backfill the start time of the request.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time of the backfill request.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Total(self):
        r"""<p>Total number of objects.</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Offset(self):
        r"""<p>Backfill the pagination starting point of the request. It is 0 when ShowAll=true.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Page size. It is always 10. When ShowAll=true, it is Total.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Timestamps(self):
        r"""<p>Timestamp sequence corresponding to the Series array (Unix seconds). Empty array when ShowAll=true.</p>
        :rtype: list of int
        """
        return self._Timestamps

    @Timestamps.setter
    def Timestamps(self, Timestamps):
        self._Timestamps = Timestamps

    @property
    def TopList(self):
        r"""<p>Object ranking list, sorted by SortKey in descending order. When ShowAll=false, it shows 10 objects on the current page (including Series); when ShowAll=true, it shows all objects (excluding Series, for CSV export).</p>
        :rtype: list of UsageRankItem
        """
        return self._TopList

    @TopList.setter
    def TopList(self, TopList):
        self._TopList = TopList

    @property
    def PageStats(self):
        r"""<p>Pagination statistics result</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        """
        return self._PageStats

    @PageStats.setter
    def PageStats(self, PageStats):
        self._PageStats = PageStats

    @property
    def TotalStats(self):
        r"""<p>Total statistics result</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        """
        return self._TotalStats

    @TotalStats.setter
    def TotalStats(self, TotalStats):
        self._TotalStats = TotalStats

    @property
    def SortKey(self):
        r"""<p>Sorting index key</p>
        :rtype: str
        """
        return self._SortKey

    @SortKey.setter
    def SortKey(self, SortKey):
        self._SortKey = SortKey

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Dimension = params.get("Dimension")
        self._MetricType = params.get("MetricType")
        self._MetricKeys = params.get("MetricKeys")
        self._ViewName = params.get("ViewName")
        self._Period = params.get("Period")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Total = params.get("Total")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Timestamps = params.get("Timestamps")
        if params.get("TopList") is not None:
            self._TopList = []
            for item in params.get("TopList"):
                obj = UsageRankItem()
                obj._deserialize(item)
                self._TopList.append(obj)
        if params.get("PageStats") is not None:
            self._PageStats = UsageStats()
            self._PageStats._deserialize(params.get("PageStats"))
        if params.get("TotalStats") is not None:
            self._TotalStats = UsageStats()
            self._TotalStats._deserialize(params.get("TotalStats"))
        self._SortKey = params.get("SortKey")
        self._RequestId = params.get("RequestId")


class EndpointDetail(AbstractModel):
    r"""Inference service details.

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>Inference service ID.</p>
        :type EndpointId: str
        :param _WorkspaceId: <p>Affiliated enterprise Space ID.</p>
        :type WorkspaceId: str
        :param _OriginEndpointId: <p>Original inference service ID when unfolded across spaces; same as EndpointId when not unfolded.</p>
        :type OriginEndpointId: str
        :param _EndpointName: <p>Service name.</p>
        :type EndpointName: str
        :param _ModelName: <p>Model name.</p>
        :type ModelName: str
        :param _ModelId: <p>Model ID.</p>
        :type ModelId: str
        :param _Status: <p>Status. Valid values: ACTIVE (in use), INACTIVE (stopping).</p>
        :type Status: str
        :param _ServiceType: <p>Service type. Parameter Value: TEXT_GENERATION (text generation), IMAGE_GENERATION (image generation), VIDEO_GENERATION (video generation).</p>
        :type ServiceType: str
        :param _ChargeType: <p>Billing mode. Value: FREE (FREE trial), TOKEN (billing by TOKEN)</p><p>Enumeration values:</p><ul><li>FREE: FREE trial</li><li>TOKEN: billing by TOKEN</li></ul>
        :type ChargeType: str
        :param _PaymentEnabled: <p>Whether paid billing is enabled. true means the paid resource package is enabled, and false means use only the free quota.</p>
        :type PaymentEnabled: bool
        :param _ChargeDetail: <p>Billing detail info, JSON format string. Different ChargeType corresponds to different JSON structures:</p><ul><li>Free quota info (may be included in all types): {&quot;FreeQuota&quot;: {&quot;TotalQuota&quot;: 200, &quot;UsedQuota&quot;: 56, &quot;UsagePercent&quot;: 28, &quot;ExpireTime&quot;: &quot;2026-06-15T00:00:00Z&quot;}}</li><li>TPM type additionally includes: {&quot;Tpm&quot;: {&quot;TpmInputLimit&quot;: 1000, &quot;TpmOutputLimit&quot;: 1000}}</li><li>Other types: reserved for expansion.</li></ul>
        :type ChargeDetail: str
        :param _StopReason: <p>Stop reason. It is returned when the status is INACTIVE. Value: FREE_QUOTA_EXHAUSTED (free quota exhausted), NO_FREE_PACKAGE (no available free package), INSUFFICIENT_BALANCE (insufficient balance, format: INSUFFICIENT_BALANCE:&lt;resource ID to be paid&gt;), BILLING_ISOLATED (account arrears isolation), INTERNAL_ERROR (internal error). When the value is INSUFFICIENT_BALANCE, the TPM package resource ID to be paid is attached after the colon. The frontend can guide users to go to the corresponding order page to complete payment.</p>
        :type StopReason: str
        :param _TPM: <p>TPM (tokens per minute traffic throttling). If not set individually for the inference service, falls back to the default TPM value of the associated model.</p>
        :type TPM: int
        :param _AutoAdjustQuota: <p>Automatic quota adjustment</p>
        :type AutoAdjustQuota: int
        :param _RPM: <p>RPM (traffic throttling by request count per minute). If no individual setting is configured for the inference service, the default RPM value of the associated model is used.</p>
        :type RPM: int
        :param _ModelStatus: <p>Model status</p><p>Enumeration values:</p><ul><li>online: online</li><li>pre-offline: pre-offline</li><li>discontinued: stop new purchases</li><li>maintenance: maintenance</li><li>offline: offline</li></ul>
        :type ModelStatus: str
        :param _NightDiscountEnabled: <p>Whether to participate in nighttime discounts. true means the access point participates in nighttime period discount pricing, and false means it does not.</p>
        :type NightDiscountEnabled: bool
        """
        self._EndpointId = None
        self._WorkspaceId = None
        self._OriginEndpointId = None
        self._EndpointName = None
        self._ModelName = None
        self._ModelId = None
        self._Status = None
        self._ServiceType = None
        self._ChargeType = None
        self._PaymentEnabled = None
        self._ChargeDetail = None
        self._StopReason = None
        self._TPM = None
        self._AutoAdjustQuota = None
        self._RPM = None
        self._ModelStatus = None
        self._NightDiscountEnabled = None

    @property
    def EndpointId(self):
        r"""<p>Inference service ID.</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId

    @property
    def WorkspaceId(self):
        r"""<p>Affiliated enterprise Space ID.</p>
        :rtype: str
        """
        return self._WorkspaceId

    @WorkspaceId.setter
    def WorkspaceId(self, WorkspaceId):
        self._WorkspaceId = WorkspaceId

    @property
    def OriginEndpointId(self):
        r"""<p>Original inference service ID when unfolded across spaces; same as EndpointId when not unfolded.</p>
        :rtype: str
        """
        return self._OriginEndpointId

    @OriginEndpointId.setter
    def OriginEndpointId(self, OriginEndpointId):
        self._OriginEndpointId = OriginEndpointId

    @property
    def EndpointName(self):
        r"""<p>Service name.</p>
        :rtype: str
        """
        return self._EndpointName

    @EndpointName.setter
    def EndpointName(self, EndpointName):
        self._EndpointName = EndpointName

    @property
    def ModelName(self):
        r"""<p>Model name.</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def ModelId(self):
        r"""<p>Model ID.</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def Status(self):
        r"""<p>Status. Valid values: ACTIVE (in use), INACTIVE (stopping).</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ServiceType(self):
        r"""<p>Service type. Parameter Value: TEXT_GENERATION (text generation), IMAGE_GENERATION (image generation), VIDEO_GENERATION (video generation).</p>
        :rtype: str
        """
        return self._ServiceType

    @ServiceType.setter
    def ServiceType(self, ServiceType):
        self._ServiceType = ServiceType

    @property
    def ChargeType(self):
        r"""<p>Billing mode. Value: FREE (FREE trial), TOKEN (billing by TOKEN)</p><p>Enumeration values:</p><ul><li>FREE: FREE trial</li><li>TOKEN: billing by TOKEN</li></ul>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def PaymentEnabled(self):
        r"""<p>Whether paid billing is enabled. true means the paid resource package is enabled, and false means use only the free quota.</p>
        :rtype: bool
        """
        return self._PaymentEnabled

    @PaymentEnabled.setter
    def PaymentEnabled(self, PaymentEnabled):
        self._PaymentEnabled = PaymentEnabled

    @property
    def ChargeDetail(self):
        r"""<p>Billing detail info, JSON format string. Different ChargeType corresponds to different JSON structures:</p><ul><li>Free quota info (may be included in all types): {&quot;FreeQuota&quot;: {&quot;TotalQuota&quot;: 200, &quot;UsedQuota&quot;: 56, &quot;UsagePercent&quot;: 28, &quot;ExpireTime&quot;: &quot;2026-06-15T00:00:00Z&quot;}}</li><li>TPM type additionally includes: {&quot;Tpm&quot;: {&quot;TpmInputLimit&quot;: 1000, &quot;TpmOutputLimit&quot;: 1000}}</li><li>Other types: reserved for expansion.</li></ul>
        :rtype: str
        """
        return self._ChargeDetail

    @ChargeDetail.setter
    def ChargeDetail(self, ChargeDetail):
        self._ChargeDetail = ChargeDetail

    @property
    def StopReason(self):
        r"""<p>Stop reason. It is returned when the status is INACTIVE. Value: FREE_QUOTA_EXHAUSTED (free quota exhausted), NO_FREE_PACKAGE (no available free package), INSUFFICIENT_BALANCE (insufficient balance, format: INSUFFICIENT_BALANCE:&lt;resource ID to be paid&gt;), BILLING_ISOLATED (account arrears isolation), INTERNAL_ERROR (internal error). When the value is INSUFFICIENT_BALANCE, the TPM package resource ID to be paid is attached after the colon. The frontend can guide users to go to the corresponding order page to complete payment.</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def TPM(self):
        r"""<p>TPM (tokens per minute traffic throttling). If not set individually for the inference service, falls back to the default TPM value of the associated model.</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def AutoAdjustQuota(self):
        r"""<p>Automatic quota adjustment</p>
        :rtype: int
        """
        return self._AutoAdjustQuota

    @AutoAdjustQuota.setter
    def AutoAdjustQuota(self, AutoAdjustQuota):
        self._AutoAdjustQuota = AutoAdjustQuota

    @property
    def RPM(self):
        r"""<p>RPM (traffic throttling by request count per minute). If no individual setting is configured for the inference service, the default RPM value of the associated model is used.</p>
        :rtype: int
        """
        return self._RPM

    @RPM.setter
    def RPM(self, RPM):
        self._RPM = RPM

    @property
    def ModelStatus(self):
        r"""<p>Model status</p><p>Enumeration values:</p><ul><li>online: online</li><li>pre-offline: pre-offline</li><li>discontinued: stop new purchases</li><li>maintenance: maintenance</li><li>offline: offline</li></ul>
        :rtype: str
        """
        return self._ModelStatus

    @ModelStatus.setter
    def ModelStatus(self, ModelStatus):
        self._ModelStatus = ModelStatus

    @property
    def NightDiscountEnabled(self):
        r"""<p>Whether to participate in nighttime discounts. true means the access point participates in nighttime period discount pricing, and false means it does not.</p>
        :rtype: bool
        """
        return self._NightDiscountEnabled

    @NightDiscountEnabled.setter
    def NightDiscountEnabled(self, NightDiscountEnabled):
        self._NightDiscountEnabled = NightDiscountEnabled


    def _deserialize(self, params):
        self._EndpointId = params.get("EndpointId")
        self._WorkspaceId = params.get("WorkspaceId")
        self._OriginEndpointId = params.get("OriginEndpointId")
        self._EndpointName = params.get("EndpointName")
        self._ModelName = params.get("ModelName")
        self._ModelId = params.get("ModelId")
        self._Status = params.get("Status")
        self._ServiceType = params.get("ServiceType")
        self._ChargeType = params.get("ChargeType")
        self._PaymentEnabled = params.get("PaymentEnabled")
        self._ChargeDetail = params.get("ChargeDetail")
        self._StopReason = params.get("StopReason")
        self._TPM = params.get("TPM")
        self._AutoAdjustQuota = params.get("AutoAdjustQuota")
        self._RPM = params.get("RPM")
        self._ModelStatus = params.get("ModelStatus")
        self._NightDiscountEnabled = params.get("NightDiscountEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlossaryEntryInput(AbstractModel):
    r"""Create a terminology entry

    """

    def __init__(self):
        r"""
        :param _SourceTerm: Terminology of the source language. Maximum length: 1000 characters.
        :type SourceTerm: str
        :param _TargetTerm: Terminology of the target language. Maximum length: 1000 characters.
        :type TargetTerm: str
        """
        self._SourceTerm = None
        self._TargetTerm = None

    @property
    def SourceTerm(self):
        r"""Terminology of the source language. Maximum length: 1000 characters.
        :rtype: str
        """
        return self._SourceTerm

    @SourceTerm.setter
    def SourceTerm(self, SourceTerm):
        self._SourceTerm = SourceTerm

    @property
    def TargetTerm(self):
        r"""Terminology of the target language. Maximum length: 1000 characters.
        :rtype: str
        """
        return self._TargetTerm

    @TargetTerm.setter
    def TargetTerm(self, TargetTerm):
        self._TargetTerm = TargetTerm


    def _deserialize(self, params):
        self._SourceTerm = params.get("SourceTerm")
        self._TargetTerm = params.get("TargetTerm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlossaryEntryItem(AbstractModel):
    r"""Terminology entry details

    """

    def __init__(self):
        r"""
        :param _EntryId: Terminology entry ID.
        :type EntryId: str
        :param _SourceTerm: Terminology in the source language.
        :type SourceTerm: str
        :param _TargetTerm: Terminology in the target language.
        :type TargetTerm: str
        :param _UpdatedAt: Update time. Unix timestamp (ms).
        :type UpdatedAt: int
        """
        self._EntryId = None
        self._SourceTerm = None
        self._TargetTerm = None
        self._UpdatedAt = None

    @property
    def EntryId(self):
        r"""Terminology entry ID.
        :rtype: str
        """
        return self._EntryId

    @EntryId.setter
    def EntryId(self, EntryId):
        self._EntryId = EntryId

    @property
    def SourceTerm(self):
        r"""Terminology in the source language.
        :rtype: str
        """
        return self._SourceTerm

    @SourceTerm.setter
    def SourceTerm(self, SourceTerm):
        self._SourceTerm = SourceTerm

    @property
    def TargetTerm(self):
        r"""Terminology in the target language.
        :rtype: str
        """
        return self._TargetTerm

    @TargetTerm.setter
    def TargetTerm(self, TargetTerm):
        self._TargetTerm = TargetTerm

    @property
    def UpdatedAt(self):
        r"""Update time. Unix timestamp (ms).
        :rtype: int
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._EntryId = params.get("EntryId")
        self._SourceTerm = params.get("SourceTerm")
        self._TargetTerm = params.get("TargetTerm")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlossaryItem(AbstractModel):
    r"""Termbase description

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID.
        :type GlossaryId: str
        :param _Name: Termbase name.
        :type Name: str
        :param _Description: Terminology repository description.
        :type Description: str
        :param _Source: Source language code.
        :type Source: str
        :param _Target: Target language code.
        :type Target: str
        :param _CreatedTime: Creation time.
        :type CreatedTime: str
        :param _UpdatedTime: Update time.
        :type UpdatedTime: str
        """
        self._GlossaryId = None
        self._Name = None
        self._Description = None
        self._Source = None
        self._Target = None
        self._CreatedTime = None
        self._UpdatedTime = None

    @property
    def GlossaryId(self):
        r"""Termbase ID.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Name(self):
        r"""Termbase name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""Terminology repository description.
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Source(self):
        r"""Source language code.
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Target(self):
        r"""Target language code.
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def CreatedTime(self):
        r"""Creation time.
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def UpdatedTime(self):
        r"""Update time.
        :rtype: str
        """
        return self._UpdatedTime

    @UpdatedTime.setter
    def UpdatedTime(self, UpdatedTime):
        self._UpdatedTime = UpdatedTime


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Source = params.get("Source")
        self._Target = params.get("Target")
        self._CreatedTime = params.get("CreatedTime")
        self._UpdatedTime = params.get("UpdatedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Model(AbstractModel):
    r"""Model information

    """

    def __init__(self):
        r"""
        :param _ModelName: <p>Model name.</p>
        :type ModelName: str
        :param _ModelId: <p>Model ID.</p>
        :type ModelId: str
        :param _ExtraModelIds: <p>Model id alias list</p>
        :type ExtraModelIds: list of str
        :param _DisplayName: <p>Model display name.</p>
        :type DisplayName: str
        :param _Description: <p>Model description.</p>
        :type Description: str
        :param _Summary: <p>Model overview.</p>
        :type Summary: str
        :param _ModelType: <p>Model type. Parameter values: Text, Vision, Multimodal, Speech, Embedding.</p><p>Enumeration values:</p><ul><li>Text: language model</li><li>Vision: vision model</li><li>Multimodal: multimodal model</li></ul>
        :type ModelType: str
        :param _Brand: <p>Model brand.</p>
        :type Brand: str
        :param _ModelImage: <p>Model icon.</p>
        :type ModelImage: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        :param _Provider: <p>Model provider.</p>
        :type Provider: str
        :param _ProviderIntroduction: <p>Model provider details of markdown native content</p>
        :type ProviderIntroduction: str
        :param _Status: <p>Model status. Value: online, offline.</p><p>Enumeration values:</p><ul><li>online: online</li><li>pre-offline: pre-offline</li><li>discontinued: stop new purchases</li><li>maintenance: maintaining</li></ul>
        :type Status: str
        :param _Tags: <p>Tag list.</p>
        :type Tags: list of str
        :param _ModelChargingInfo: <p>Billing information list.</p>
        :type ModelChargingInfo: list of ModelChargingInfo
        :param _ModelSpec: <p>Model specification.</p>
        :type ModelSpec: :class:`tencentcloud.tokenhub.v20260322.models.ModelSpec`
        :param _ReleaseAt: <p>Release time.</p>
        :type ReleaseAt: str
        :param _RecommendWeight: <p>Recommended sequence. A smaller value indicates a higher position.</p>
        :type RecommendWeight: int
        :param _ModelAccessInfo: <p>Model access information, including the availability configuration of the model in each site and region. If empty, it means no regional information is configured and the model is unavailable.</p>
        :type ModelAccessInfo: :class:`tencentcloud.tokenhub.v20260322.models.ModelAccessInfo`
        :param _FreeTrialInfo: <p>Trial package information.</p>
        :type FreeTrialInfo: :class:`tencentcloud.tokenhub.v20260322.models.ModelFreeTrialInfo`
        :param _OfflineAt: <p>Model decommissioning time. When Status=pre-offline, the model decommissioning time will be configured.</p>
        :type OfflineAt: str
        :param _DiscontinuedAt: <p>Cessation of purchase time</p>
        :type DiscontinuedAt: str
        """
        self._ModelName = None
        self._ModelId = None
        self._ExtraModelIds = None
        self._DisplayName = None
        self._Description = None
        self._Summary = None
        self._ModelType = None
        self._Brand = None
        self._ModelImage = None
        self._Provider = None
        self._ProviderIntroduction = None
        self._Status = None
        self._Tags = None
        self._ModelChargingInfo = None
        self._ModelSpec = None
        self._ReleaseAt = None
        self._RecommendWeight = None
        self._ModelAccessInfo = None
        self._FreeTrialInfo = None
        self._OfflineAt = None
        self._DiscontinuedAt = None

    @property
    def ModelName(self):
        r"""<p>Model name.</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def ModelId(self):
        r"""<p>Model ID.</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def ExtraModelIds(self):
        r"""<p>Model id alias list</p>
        :rtype: list of str
        """
        return self._ExtraModelIds

    @ExtraModelIds.setter
    def ExtraModelIds(self, ExtraModelIds):
        self._ExtraModelIds = ExtraModelIds

    @property
    def DisplayName(self):
        r"""<p>Model display name.</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Description(self):
        r"""<p>Model description.</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Summary(self):
        r"""<p>Model overview.</p>
        :rtype: str
        """
        return self._Summary

    @Summary.setter
    def Summary(self, Summary):
        self._Summary = Summary

    @property
    def ModelType(self):
        r"""<p>Model type. Parameter values: Text, Vision, Multimodal, Speech, Embedding.</p><p>Enumeration values:</p><ul><li>Text: language model</li><li>Vision: vision model</li><li>Multimodal: multimodal model</li></ul>
        :rtype: str
        """
        return self._ModelType

    @ModelType.setter
    def ModelType(self, ModelType):
        self._ModelType = ModelType

    @property
    def Brand(self):
        r"""<p>Model brand.</p>
        :rtype: str
        """
        return self._Brand

    @Brand.setter
    def Brand(self, Brand):
        self._Brand = Brand

    @property
    def ModelImage(self):
        r"""<p>Model icon.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        """
        return self._ModelImage

    @ModelImage.setter
    def ModelImage(self, ModelImage):
        self._ModelImage = ModelImage

    @property
    def Provider(self):
        r"""<p>Model provider.</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def ProviderIntroduction(self):
        r"""<p>Model provider details of markdown native content</p>
        :rtype: str
        """
        return self._ProviderIntroduction

    @ProviderIntroduction.setter
    def ProviderIntroduction(self, ProviderIntroduction):
        self._ProviderIntroduction = ProviderIntroduction

    @property
    def Status(self):
        r"""<p>Model status. Value: online, offline.</p><p>Enumeration values:</p><ul><li>online: online</li><li>pre-offline: pre-offline</li><li>discontinued: stop new purchases</li><li>maintenance: maintaining</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Tags(self):
        r"""<p>Tag list.</p>
        :rtype: list of str
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ModelChargingInfo(self):
        r"""<p>Billing information list.</p>
        :rtype: list of ModelChargingInfo
        """
        return self._ModelChargingInfo

    @ModelChargingInfo.setter
    def ModelChargingInfo(self, ModelChargingInfo):
        self._ModelChargingInfo = ModelChargingInfo

    @property
    def ModelSpec(self):
        r"""<p>Model specification.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelSpec`
        """
        return self._ModelSpec

    @ModelSpec.setter
    def ModelSpec(self, ModelSpec):
        self._ModelSpec = ModelSpec

    @property
    def ReleaseAt(self):
        r"""<p>Release time.</p>
        :rtype: str
        """
        return self._ReleaseAt

    @ReleaseAt.setter
    def ReleaseAt(self, ReleaseAt):
        self._ReleaseAt = ReleaseAt

    @property
    def RecommendWeight(self):
        r"""<p>Recommended sequence. A smaller value indicates a higher position.</p>
        :rtype: int
        """
        return self._RecommendWeight

    @RecommendWeight.setter
    def RecommendWeight(self, RecommendWeight):
        self._RecommendWeight = RecommendWeight

    @property
    def ModelAccessInfo(self):
        r"""<p>Model access information, including the availability configuration of the model in each site and region. If empty, it means no regional information is configured and the model is unavailable.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelAccessInfo`
        """
        return self._ModelAccessInfo

    @ModelAccessInfo.setter
    def ModelAccessInfo(self, ModelAccessInfo):
        self._ModelAccessInfo = ModelAccessInfo

    @property
    def FreeTrialInfo(self):
        r"""<p>Trial package information.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelFreeTrialInfo`
        """
        return self._FreeTrialInfo

    @FreeTrialInfo.setter
    def FreeTrialInfo(self, FreeTrialInfo):
        self._FreeTrialInfo = FreeTrialInfo

    @property
    def OfflineAt(self):
        r"""<p>Model decommissioning time. When Status=pre-offline, the model decommissioning time will be configured.</p>
        :rtype: str
        """
        return self._OfflineAt

    @OfflineAt.setter
    def OfflineAt(self, OfflineAt):
        self._OfflineAt = OfflineAt

    @property
    def DiscontinuedAt(self):
        r"""<p>Cessation of purchase time</p>
        :rtype: str
        """
        return self._DiscontinuedAt

    @DiscontinuedAt.setter
    def DiscontinuedAt(self, DiscontinuedAt):
        self._DiscontinuedAt = DiscontinuedAt


    def _deserialize(self, params):
        self._ModelName = params.get("ModelName")
        self._ModelId = params.get("ModelId")
        self._ExtraModelIds = params.get("ExtraModelIds")
        self._DisplayName = params.get("DisplayName")
        self._Description = params.get("Description")
        self._Summary = params.get("Summary")
        self._ModelType = params.get("ModelType")
        self._Brand = params.get("Brand")
        if params.get("ModelImage") is not None:
            self._ModelImage = ModelImage()
            self._ModelImage._deserialize(params.get("ModelImage"))
        self._Provider = params.get("Provider")
        self._ProviderIntroduction = params.get("ProviderIntroduction")
        self._Status = params.get("Status")
        self._Tags = params.get("Tags")
        if params.get("ModelChargingInfo") is not None:
            self._ModelChargingInfo = []
            for item in params.get("ModelChargingInfo"):
                obj = ModelChargingInfo()
                obj._deserialize(item)
                self._ModelChargingInfo.append(obj)
        if params.get("ModelSpec") is not None:
            self._ModelSpec = ModelSpec()
            self._ModelSpec._deserialize(params.get("ModelSpec"))
        self._ReleaseAt = params.get("ReleaseAt")
        self._RecommendWeight = params.get("RecommendWeight")
        if params.get("ModelAccessInfo") is not None:
            self._ModelAccessInfo = ModelAccessInfo()
            self._ModelAccessInfo._deserialize(params.get("ModelAccessInfo"))
        if params.get("FreeTrialInfo") is not None:
            self._FreeTrialInfo = ModelFreeTrialInfo()
            self._FreeTrialInfo._deserialize(params.get("FreeTrialInfo"))
        self._OfflineAt = params.get("OfflineAt")
        self._DiscontinuedAt = params.get("DiscontinuedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelAccessInfo(AbstractModel):
    r"""Model access information

    """

    def __init__(self):
        r"""
        :param _ModelSiteRegions: List of regional availability for each site. If empty, it means no regional information is configured and the model is unavailable.
        :type ModelSiteRegions: list of ModelSiteRegion
        """
        self._ModelSiteRegions = None

    @property
    def ModelSiteRegions(self):
        r"""List of regional availability for each site. If empty, it means no regional information is configured and the model is unavailable.
        :rtype: list of ModelSiteRegion
        """
        return self._ModelSiteRegions

    @ModelSiteRegions.setter
    def ModelSiteRegions(self, ModelSiteRegions):
        self._ModelSiteRegions = ModelSiteRegions


    def _deserialize(self, params):
        if params.get("ModelSiteRegions") is not None:
            self._ModelSiteRegions = []
            for item in params.get("ModelSiteRegions"):
                obj = ModelSiteRegion()
                obj._deserialize(item)
                self._ModelSiteRegions.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelCapability(AbstractModel):
    r"""Model capability information

    """

    def __init__(self):
        r"""
        :param _CapabilityName: <p>Capability flag.</p><p>Enumeration values:</p><ul><li>DeepThink: Deep thinking</li><li>StructOutput: Structured output</li><li>WebSearch: Online search</li><li>FunctionCall: Function Calling</li><li>InputText: Text input</li><li>InputImage: Image input</li><li>InputVideo: Video input</li><li>InputAudio: Audio input</li><li>Input3DModelFile: 3D model file input</li><li>InputFile: File input</li><li>OutputText: Text output</li><li>OutputImage: Image output</li><li>OutputVideo: Video output</li><li>OutputAudio: Audio output</li><li>Output3DModelFile: 3D model file output</li><li>CompletionsAPI: Completions API</li><li>AnthropicAPI: Anthropic API</li><li>ResponsesAPI: Response API</li></ul>
        :type CapabilityName: str
        :param _CapabilityValue: <p>Capacity value.</p><p>Enumeration values:</p><ul><li>true: support</li></ul>
        :type CapabilityValue: str
        :param _DisplayName: <p>Capacity display name.</p>
        :type DisplayName: str
        :param _Description: <p>Capability description.</p>
        :type Description: str
        """
        self._CapabilityName = None
        self._CapabilityValue = None
        self._DisplayName = None
        self._Description = None

    @property
    def CapabilityName(self):
        r"""<p>Capability flag.</p><p>Enumeration values:</p><ul><li>DeepThink: Deep thinking</li><li>StructOutput: Structured output</li><li>WebSearch: Online search</li><li>FunctionCall: Function Calling</li><li>InputText: Text input</li><li>InputImage: Image input</li><li>InputVideo: Video input</li><li>InputAudio: Audio input</li><li>Input3DModelFile: 3D model file input</li><li>InputFile: File input</li><li>OutputText: Text output</li><li>OutputImage: Image output</li><li>OutputVideo: Video output</li><li>OutputAudio: Audio output</li><li>Output3DModelFile: 3D model file output</li><li>CompletionsAPI: Completions API</li><li>AnthropicAPI: Anthropic API</li><li>ResponsesAPI: Response API</li></ul>
        :rtype: str
        """
        return self._CapabilityName

    @CapabilityName.setter
    def CapabilityName(self, CapabilityName):
        self._CapabilityName = CapabilityName

    @property
    def CapabilityValue(self):
        r"""<p>Capacity value.</p><p>Enumeration values:</p><ul><li>true: support</li></ul>
        :rtype: str
        """
        return self._CapabilityValue

    @CapabilityValue.setter
    def CapabilityValue(self, CapabilityValue):
        self._CapabilityValue = CapabilityValue

    @property
    def DisplayName(self):
        r"""<p>Capacity display name.</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Description(self):
        r"""<p>Capability description.</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._CapabilityName = params.get("CapabilityName")
        self._CapabilityValue = params.get("CapabilityValue")
        self._DisplayName = params.get("DisplayName")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelChargingInfo(AbstractModel):
    r"""Billing information of the model

    """

    def __init__(self):
        r"""
        :param _Type: Billing type. Valid values: Uniform (unified billing), Tiered (tiered billing).
        :type Type: str
        :param _Name: Billing item name. For tiered billing, it indicates the interval flag. For unified billing, it is empty.
        :type Name: str
        :param _Scenario: Billing scenario, used to distinguish billing for different features of the same product.
        :type Scenario: str
        :param _ChargingItems: Billing entry list. The sequence is the frontend display order.
        :type ChargingItems: list of ModelChargingItem
        :param _ChargeUnit: Billing unit. Values: TOKEN, COUNT, CREDIT, PICTURE.
        :type ChargeUnit: str
        :param _Reference: Billing reference link.
        :type Reference: str
        """
        self._Type = None
        self._Name = None
        self._Scenario = None
        self._ChargingItems = None
        self._ChargeUnit = None
        self._Reference = None

    @property
    def Type(self):
        r"""Billing type. Valid values: Uniform (unified billing), Tiered (tiered billing).
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Name(self):
        r"""Billing item name. For tiered billing, it indicates the interval flag. For unified billing, it is empty.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Scenario(self):
        r"""Billing scenario, used to distinguish billing for different features of the same product.
        :rtype: str
        """
        return self._Scenario

    @Scenario.setter
    def Scenario(self, Scenario):
        self._Scenario = Scenario

    @property
    def ChargingItems(self):
        r"""Billing entry list. The sequence is the frontend display order.
        :rtype: list of ModelChargingItem
        """
        return self._ChargingItems

    @ChargingItems.setter
    def ChargingItems(self, ChargingItems):
        self._ChargingItems = ChargingItems

    @property
    def ChargeUnit(self):
        r"""Billing unit. Values: TOKEN, COUNT, CREDIT, PICTURE.
        :rtype: str
        """
        return self._ChargeUnit

    @ChargeUnit.setter
    def ChargeUnit(self, ChargeUnit):
        self._ChargeUnit = ChargeUnit

    @property
    def Reference(self):
        r"""Billing reference link.
        :rtype: str
        """
        return self._Reference

    @Reference.setter
    def Reference(self, Reference):
        self._Reference = Reference


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Name = params.get("Name")
        self._Scenario = params.get("Scenario")
        if params.get("ChargingItems") is not None:
            self._ChargingItems = []
            for item in params.get("ChargingItems"):
                obj = ModelChargingItem()
                obj._deserialize(item)
                self._ChargingItems.append(obj)
        self._ChargeUnit = params.get("ChargeUnit")
        self._Reference = params.get("Reference")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelChargingItem(AbstractModel):
    r"""Billing entry

    """

    def __init__(self):
        r"""
        :param _PriceName: <p>Price dimension flag. Values: Input, Output, Cache, Thinking, BatchInput, BatchOutput, BatchCache, ImageInput, ImageOutput, Search.</p>
        :type PriceName: str
        :param _DisplayName: 
        :type DisplayName: str
        :param _Price: <p>Price value.</p>
        :type Price: str
        :param _PriceUnit: <p>Price unit. The backend directly provides text in the current language (for example, CNY/million tokens, CNY/image, points/time).</p>
        :type PriceUnit: str
        :param _PeakPrice: <p>Peak price. Being empty indicates no peak pricing</p>
        :type PeakPrice: str
        :param _Specification: <p>Specifications description. For example, vision/speech models have values (such as with reference video 540P, image-to-video first frame 720P, action control 1080P, audio - unspecified timbre). Other models are empty.</p>
        :type Specification: str
        :param _Usage: <p>Token amount description. For example, vision/speech models have a value (such as 62,500 Tokens for the first second, and 15,625 Tokens per second subsequently), while other models are empty.</p>
        :type Usage: str
        :param _ReferencePrice: <p>Reference/estimated charge description. For example, vision/speech models have values (such as 0.625 CNY for the first second, 0.15625 CNY for each subsequent second). Other models are empty.</p>
        :type ReferencePrice: str
        """
        self._PriceName = None
        self._DisplayName = None
        self._Price = None
        self._PriceUnit = None
        self._PeakPrice = None
        self._Specification = None
        self._Usage = None
        self._ReferencePrice = None

    @property
    def PriceName(self):
        r"""<p>Price dimension flag. Values: Input, Output, Cache, Thinking, BatchInput, BatchOutput, BatchCache, ImageInput, ImageOutput, Search.</p>
        :rtype: str
        """
        return self._PriceName

    @PriceName.setter
    def PriceName(self, PriceName):
        self._PriceName = PriceName

    @property
    def DisplayName(self):
        r"""
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Price(self):
        r"""<p>Price value.</p>
        :rtype: str
        """
        return self._Price

    @Price.setter
    def Price(self, Price):
        self._Price = Price

    @property
    def PriceUnit(self):
        r"""<p>Price unit. The backend directly provides text in the current language (for example, CNY/million tokens, CNY/image, points/time).</p>
        :rtype: str
        """
        return self._PriceUnit

    @PriceUnit.setter
    def PriceUnit(self, PriceUnit):
        self._PriceUnit = PriceUnit

    @property
    def PeakPrice(self):
        r"""<p>Peak price. Being empty indicates no peak pricing</p>
        :rtype: str
        """
        return self._PeakPrice

    @PeakPrice.setter
    def PeakPrice(self, PeakPrice):
        self._PeakPrice = PeakPrice

    @property
    def Specification(self):
        r"""<p>Specifications description. For example, vision/speech models have values (such as with reference video 540P, image-to-video first frame 720P, action control 1080P, audio - unspecified timbre). Other models are empty.</p>
        :rtype: str
        """
        return self._Specification

    @Specification.setter
    def Specification(self, Specification):
        self._Specification = Specification

    @property
    def Usage(self):
        r"""<p>Token amount description. For example, vision/speech models have a value (such as 62,500 Tokens for the first second, and 15,625 Tokens per second subsequently), while other models are empty.</p>
        :rtype: str
        """
        return self._Usage

    @Usage.setter
    def Usage(self, Usage):
        self._Usage = Usage

    @property
    def ReferencePrice(self):
        r"""<p>Reference/estimated charge description. For example, vision/speech models have values (such as 0.625 CNY for the first second, 0.15625 CNY for each subsequent second). Other models are empty.</p>
        :rtype: str
        """
        return self._ReferencePrice

    @ReferencePrice.setter
    def ReferencePrice(self, ReferencePrice):
        self._ReferencePrice = ReferencePrice


    def _deserialize(self, params):
        self._PriceName = params.get("PriceName")
        self._DisplayName = params.get("DisplayName")
        self._Price = params.get("Price")
        self._PriceUnit = params.get("PriceUnit")
        self._PeakPrice = params.get("PeakPrice")
        self._Specification = params.get("Specification")
        self._Usage = params.get("Usage")
        self._ReferencePrice = params.get("ReferencePrice")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelEndpointView(AbstractModel):
    r"""Overview information of model access points

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>Inference service ID. The default gateway creation ID is identical to the model ID; console custom inference services start with ep-.</p>
        :type EndpointId: str
        :param _EndpointName: <p>Inference service name. It is the same as ModelId when inactive.</p>
        :type EndpointName: str
        :param _ModelId: <p>Model ID.</p>
        :type ModelId: str
        :param _ExtraModelIds: <p>Model id alias list</p>
        :type ExtraModelIds: list of str
        :param _ModelName: <p>Model name.</p>
        :type ModelName: str
        :param _Status: <p>Status. Valid values: ACTIVE (running), INACTIVE (stopped).</p>
        :type Status: str
        :param _ModelStatus: <p>Model status</p><p>Enumeration values:</p><ul><li>online: online</li><li>pre-offline: pre-offline</li><li>discontinued: stop new purchases</li><li>maintenance: maintaining</li><li>offline: offline</li></ul>
        :type ModelStatus: str
        :param _ModelChargeUnit: <p>Model billing unit (model dimension attribute, different from billing mode ChargeType). Values: TOKEN, COUNT, CREDIT, PICTURE. Empty when inactive.</p>
        :type ModelChargeUnit: str
        :param _ServiceType: <p>Service type. Fixed as TEXT_GENERATION (text generation).</p>
        :type ServiceType: str
        :param _ChargeType: <p>Billing mode. Parameter Value: FREE (FREE trial), TOKEN (billing by TOKEN). Empty when inactive.</p>
        :type ChargeType: str
        :param _PaymentEnabled: <p>Whether postpaid mode is enabled. true means enabled, and false means not enabled. false when inactive.</p>
        :type PaymentEnabled: bool
        :param _ChargeDetail: <p>Billing detailed information, JSON format string, including free quota amount and other information. Empty when inactive.</p>
        :type ChargeDetail: str
        :param _StopReason: <p>Stop reason. Returned when the status is INACTIVE. Values: FREE_QUOTA_EXHAUSTED (free quota exhausted), NO_FREE_PACKAGE (no available free package), INSUFFICIENT_BALANCE (insufficient balance), BILLING_ISOLATED (account arrears isolation), INTERNAL_ERROR (internal error).</p>
        :type StopReason: str
        :param _RPM: <p>rpm limit of the inference service. If not set, it is shown based on the model-dimensional rpm limit.</p>
        :type RPM: int
        :param _TPM: <p>tpm limit of the inference service. If not set, it is shown based on the model dimension tpm limit.</p>
        :type TPM: int
        :param _ModelImage: <p>Model icon.</p>
        :type ModelImage: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        :param _OfflineAt: <p>Model decommissioning time. When Status=pre-offline, the model decommissioning time will be configured.</p>
        :type OfflineAt: str
        :param _DiscontinuedAt: <p>Cessation of purchase time</p>
        :type DiscontinuedAt: str
        :param _NightDiscountEnabled: <p>Whether to participate in nighttime discounts. true means the access point participates in nighttime period discount pricing, and false means it does not.</p>
        :type NightDiscountEnabled: bool
        """
        self._EndpointId = None
        self._EndpointName = None
        self._ModelId = None
        self._ExtraModelIds = None
        self._ModelName = None
        self._Status = None
        self._ModelStatus = None
        self._ModelChargeUnit = None
        self._ServiceType = None
        self._ChargeType = None
        self._PaymentEnabled = None
        self._ChargeDetail = None
        self._StopReason = None
        self._RPM = None
        self._TPM = None
        self._ModelImage = None
        self._OfflineAt = None
        self._DiscontinuedAt = None
        self._NightDiscountEnabled = None

    @property
    def EndpointId(self):
        r"""<p>Inference service ID. The default gateway creation ID is identical to the model ID; console custom inference services start with ep-.</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId

    @property
    def EndpointName(self):
        r"""<p>Inference service name. It is the same as ModelId when inactive.</p>
        :rtype: str
        """
        return self._EndpointName

    @EndpointName.setter
    def EndpointName(self, EndpointName):
        self._EndpointName = EndpointName

    @property
    def ModelId(self):
        r"""<p>Model ID.</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def ExtraModelIds(self):
        r"""<p>Model id alias list</p>
        :rtype: list of str
        """
        return self._ExtraModelIds

    @ExtraModelIds.setter
    def ExtraModelIds(self, ExtraModelIds):
        self._ExtraModelIds = ExtraModelIds

    @property
    def ModelName(self):
        r"""<p>Model name.</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def Status(self):
        r"""<p>Status. Valid values: ACTIVE (running), INACTIVE (stopped).</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ModelStatus(self):
        r"""<p>Model status</p><p>Enumeration values:</p><ul><li>online: online</li><li>pre-offline: pre-offline</li><li>discontinued: stop new purchases</li><li>maintenance: maintaining</li><li>offline: offline</li></ul>
        :rtype: str
        """
        return self._ModelStatus

    @ModelStatus.setter
    def ModelStatus(self, ModelStatus):
        self._ModelStatus = ModelStatus

    @property
    def ModelChargeUnit(self):
        r"""<p>Model billing unit (model dimension attribute, different from billing mode ChargeType). Values: TOKEN, COUNT, CREDIT, PICTURE. Empty when inactive.</p>
        :rtype: str
        """
        return self._ModelChargeUnit

    @ModelChargeUnit.setter
    def ModelChargeUnit(self, ModelChargeUnit):
        self._ModelChargeUnit = ModelChargeUnit

    @property
    def ServiceType(self):
        r"""<p>Service type. Fixed as TEXT_GENERATION (text generation).</p>
        :rtype: str
        """
        return self._ServiceType

    @ServiceType.setter
    def ServiceType(self, ServiceType):
        self._ServiceType = ServiceType

    @property
    def ChargeType(self):
        r"""<p>Billing mode. Parameter Value: FREE (FREE trial), TOKEN (billing by TOKEN). Empty when inactive.</p>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def PaymentEnabled(self):
        r"""<p>Whether postpaid mode is enabled. true means enabled, and false means not enabled. false when inactive.</p>
        :rtype: bool
        """
        return self._PaymentEnabled

    @PaymentEnabled.setter
    def PaymentEnabled(self, PaymentEnabled):
        self._PaymentEnabled = PaymentEnabled

    @property
    def ChargeDetail(self):
        r"""<p>Billing detailed information, JSON format string, including free quota amount and other information. Empty when inactive.</p>
        :rtype: str
        """
        return self._ChargeDetail

    @ChargeDetail.setter
    def ChargeDetail(self, ChargeDetail):
        self._ChargeDetail = ChargeDetail

    @property
    def StopReason(self):
        r"""<p>Stop reason. Returned when the status is INACTIVE. Values: FREE_QUOTA_EXHAUSTED (free quota exhausted), NO_FREE_PACKAGE (no available free package), INSUFFICIENT_BALANCE (insufficient balance), BILLING_ISOLATED (account arrears isolation), INTERNAL_ERROR (internal error).</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def RPM(self):
        r"""<p>rpm limit of the inference service. If not set, it is shown based on the model-dimensional rpm limit.</p>
        :rtype: int
        """
        return self._RPM

    @RPM.setter
    def RPM(self, RPM):
        self._RPM = RPM

    @property
    def TPM(self):
        r"""<p>tpm limit of the inference service. If not set, it is shown based on the model dimension tpm limit.</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def ModelImage(self):
        r"""<p>Model icon.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        """
        return self._ModelImage

    @ModelImage.setter
    def ModelImage(self, ModelImage):
        self._ModelImage = ModelImage

    @property
    def OfflineAt(self):
        r"""<p>Model decommissioning time. When Status=pre-offline, the model decommissioning time will be configured.</p>
        :rtype: str
        """
        return self._OfflineAt

    @OfflineAt.setter
    def OfflineAt(self, OfflineAt):
        self._OfflineAt = OfflineAt

    @property
    def DiscontinuedAt(self):
        r"""<p>Cessation of purchase time</p>
        :rtype: str
        """
        return self._DiscontinuedAt

    @DiscontinuedAt.setter
    def DiscontinuedAt(self, DiscontinuedAt):
        self._DiscontinuedAt = DiscontinuedAt

    @property
    def NightDiscountEnabled(self):
        r"""<p>Whether to participate in nighttime discounts. true means the access point participates in nighttime period discount pricing, and false means it does not.</p>
        :rtype: bool
        """
        return self._NightDiscountEnabled

    @NightDiscountEnabled.setter
    def NightDiscountEnabled(self, NightDiscountEnabled):
        self._NightDiscountEnabled = NightDiscountEnabled


    def _deserialize(self, params):
        self._EndpointId = params.get("EndpointId")
        self._EndpointName = params.get("EndpointName")
        self._ModelId = params.get("ModelId")
        self._ExtraModelIds = params.get("ExtraModelIds")
        self._ModelName = params.get("ModelName")
        self._Status = params.get("Status")
        self._ModelStatus = params.get("ModelStatus")
        self._ModelChargeUnit = params.get("ModelChargeUnit")
        self._ServiceType = params.get("ServiceType")
        self._ChargeType = params.get("ChargeType")
        self._PaymentEnabled = params.get("PaymentEnabled")
        self._ChargeDetail = params.get("ChargeDetail")
        self._StopReason = params.get("StopReason")
        self._RPM = params.get("RPM")
        self._TPM = params.get("TPM")
        if params.get("ModelImage") is not None:
            self._ModelImage = ModelImage()
            self._ModelImage._deserialize(params.get("ModelImage"))
        self._OfflineAt = params.get("OfflineAt")
        self._DiscontinuedAt = params.get("DiscontinuedAt")
        self._NightDiscountEnabled = params.get("NightDiscountEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelFreeTrialInfo(AbstractModel):
    r"""Model experience package information

    """

    def __init__(self):
        r"""
        :param _RecommendWeight: Recommended sequence. A smaller value indicates a higher position. If empty, the default model weight is used.
        :type RecommendWeight: int
        :param _CapacitySize: Experience package capacity.
        :type CapacitySize: int
        :param _Unit: Capacity unit. Value: token.
        :type Unit: str
        :param _ValidityDays: Validity period in days (for example, 90 days). Being empty indicates no deadline.
        :type ValidityDays: int
        """
        self._RecommendWeight = None
        self._CapacitySize = None
        self._Unit = None
        self._ValidityDays = None

    @property
    def RecommendWeight(self):
        r"""Recommended sequence. A smaller value indicates a higher position. If empty, the default model weight is used.
        :rtype: int
        """
        return self._RecommendWeight

    @RecommendWeight.setter
    def RecommendWeight(self, RecommendWeight):
        self._RecommendWeight = RecommendWeight

    @property
    def CapacitySize(self):
        r"""Experience package capacity.
        :rtype: int
        """
        return self._CapacitySize

    @CapacitySize.setter
    def CapacitySize(self, CapacitySize):
        self._CapacitySize = CapacitySize

    @property
    def Unit(self):
        r"""Capacity unit. Value: token.
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def ValidityDays(self):
        r"""Validity period in days (for example, 90 days). Being empty indicates no deadline.
        :rtype: int
        """
        return self._ValidityDays

    @ValidityDays.setter
    def ValidityDays(self, ValidityDays):
        self._ValidityDays = ValidityDays


    def _deserialize(self, params):
        self._RecommendWeight = params.get("RecommendWeight")
        self._CapacitySize = params.get("CapacitySize")
        self._Unit = params.get("Unit")
        self._ValidityDays = params.get("ValidityDays")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelImage(AbstractModel):
    r"""Model icon information

    """

    def __init__(self):
        r"""
        :param _Url: Icon URL.
        :type Url: str
        """
        self._Url = None

    @property
    def Url(self):
        r"""Icon URL.
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url


    def _deserialize(self, params):
        self._Url = params.get("Url")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelSiteRegion(AbstractModel):
    r"""Site and regional information of the online model

    """

    def __init__(self):
        r"""
        :param _Site: Site identifier. Values: domestic (domestic site), international (international site).
        :type Site: str
        :param _Regions: List of available regions under this site, following Tencent Cloud standard region codes (for example, ap-guangzhou, ap-beijing, ap-singapore, na-siliconvalley). An empty array means no available regions for this site.
        :type Regions: list of str
        """
        self._Site = None
        self._Regions = None

    @property
    def Site(self):
        r"""Site identifier. Values: domestic (domestic site), international (international site).
        :rtype: str
        """
        return self._Site

    @Site.setter
    def Site(self, Site):
        self._Site = Site

    @property
    def Regions(self):
        r"""List of available regions under this site, following Tencent Cloud standard region codes (for example, ap-guangzhou, ap-beijing, ap-singapore, na-siliconvalley). An empty array means no available regions for this site.
        :rtype: list of str
        """
        return self._Regions

    @Regions.setter
    def Regions(self, Regions):
        self._Regions = Regions


    def _deserialize(self, params):
        self._Site = params.get("Site")
        self._Regions = params.get("Regions")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelSpec(AbstractModel):
    r"""Model specification information

    """

    def __init__(self):
        r"""
        :param _TPM: Tokens processed Per Minute.
        :type TPM: str
        :param _QPM: Queries Per Minute.
        :type QPM: str
        :param _MaxInputToken: Maximum input Token length.
        :type MaxInputToken: str
        :param _MaxOutputToken: Maximum output Token length.
        :type MaxOutputToken: str
        :param _ContextLength: Context window length.
        :type ContextLength: str
        :param _Concurrency: Number of concurrencies.
        :type Concurrency: str
        :param _InputDescription: Input requirement description.
        :type InputDescription: str
        """
        self._TPM = None
        self._QPM = None
        self._MaxInputToken = None
        self._MaxOutputToken = None
        self._ContextLength = None
        self._Concurrency = None
        self._InputDescription = None

    @property
    def TPM(self):
        r"""Tokens processed Per Minute.
        :rtype: str
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def QPM(self):
        r"""Queries Per Minute.
        :rtype: str
        """
        return self._QPM

    @QPM.setter
    def QPM(self, QPM):
        self._QPM = QPM

    @property
    def MaxInputToken(self):
        r"""Maximum input Token length.
        :rtype: str
        """
        return self._MaxInputToken

    @MaxInputToken.setter
    def MaxInputToken(self, MaxInputToken):
        self._MaxInputToken = MaxInputToken

    @property
    def MaxOutputToken(self):
        r"""Maximum output Token length.
        :rtype: str
        """
        return self._MaxOutputToken

    @MaxOutputToken.setter
    def MaxOutputToken(self, MaxOutputToken):
        self._MaxOutputToken = MaxOutputToken

    @property
    def ContextLength(self):
        r"""Context window length.
        :rtype: str
        """
        return self._ContextLength

    @ContextLength.setter
    def ContextLength(self, ContextLength):
        self._ContextLength = ContextLength

    @property
    def Concurrency(self):
        r"""Number of concurrencies.
        :rtype: str
        """
        return self._Concurrency

    @Concurrency.setter
    def Concurrency(self, Concurrency):
        self._Concurrency = Concurrency

    @property
    def InputDescription(self):
        r"""Input requirement description.
        :rtype: str
        """
        return self._InputDescription

    @InputDescription.setter
    def InputDescription(self, InputDescription):
        self._InputDescription = InputDescription


    def _deserialize(self, params):
        self._TPM = params.get("TPM")
        self._QPM = params.get("QPM")
        self._MaxInputToken = params.get("MaxInputToken")
        self._MaxOutputToken = params.get("MaxOutputToken")
        self._ContextLength = params.get("ContextLength")
        self._Concurrency = params.get("Concurrency")
        self._InputDescription = params.get("InputDescription")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyBindingsRequest(AbstractModel):
    r"""ModifyApiKeyBindings request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID.
        :type ApiKeyId: str
        :param _Platform: Platform type. Value: maas.
        :type Platform: str
        :param _BindType: Binding type. Valid values: all (all models and access points), model_all_endpoint_custom (all models + custom access points), model_custom_endpoint_all (custom models + all access points), model_custom_endpoint_custom (custom models + custom access points).
        :type BindType: str
        :param _Bindings: List of models or service bindings of the API key after modification
        :type Bindings: list of BindingItem
        """
        self._ApiKeyId = None
        self._Platform = None
        self._BindType = None
        self._Bindings = None

    @property
    def ApiKeyId(self):
        r"""API Key ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""Platform type. Value: maas.
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def BindType(self):
        r"""Binding type. Valid values: all (all models and access points), model_all_endpoint_custom (all models + custom access points), model_custom_endpoint_all (custom models + all access points), model_custom_endpoint_custom (custom models + custom access points).
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def Bindings(self):
        r"""List of models or service bindings of the API key after modification
        :rtype: list of BindingItem
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        self._BindType = params.get("BindType")
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = BindingItem()
                obj._deserialize(item)
                self._Bindings.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyBindingsResponse(AbstractModel):
    r"""ModifyApiKeyBindings response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyApiKeyInfoRequest(AbstractModel):
    r"""ModifyApiKeyInfo request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID.</p>
        :type ApiKeyId: str
        :param _Platform: <p>Platform type. Value: maas.</p>
        :type Platform: str
        :param _ApiKeyName: <p>API key name. Maximum 128 characters. Not passing it means no modification.</p>
        :type ApiKeyName: str
        :param _Remark: <p>Remarks.</p>
        :type Remark: str
        :param _IpWhitelist: <p>IP allowlist. Supports IPv4 (for example, 1.2.3.4) and CIDR (for example, 10.0.0.0/24) formats. IPv6 is not currently supported. Up to 50 entries, duplicates not supported. Pass an empty array to clear the allowlist (no IP limit). If not passed, no modification is made.</p>
        :type IpWhitelist: list of str
        :param _QuotasDesired: <p>[To modify the quota, the QuotaDesired parameter is recommended] Desired state of Token quota. Optional. If not passed, no modification is made. Passing an empty array means clearing. It is mutually exclusive with the Quotas (Token quota configuration) field and cannot be passed at the same time.</p>
        :type QuotasDesired: list of QuotasDesired
        """
        self._ApiKeyId = None
        self._Platform = None
        self._ApiKeyName = None
        self._Remark = None
        self._IpWhitelist = None
        self._QuotasDesired = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID.</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>Platform type. Value: maas.</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def ApiKeyName(self):
        r"""<p>API key name. Maximum 128 characters. Not passing it means no modification.</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def Remark(self):
        r"""<p>Remarks.</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def IpWhitelist(self):
        r"""<p>IP allowlist. Supports IPv4 (for example, 1.2.3.4) and CIDR (for example, 10.0.0.0/24) formats. IPv6 is not currently supported. Up to 50 entries, duplicates not supported. Pass an empty array to clear the allowlist (no IP limit). If not passed, no modification is made.</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def QuotasDesired(self):
        r"""<p>[To modify the quota, the QuotaDesired parameter is recommended] Desired state of Token quota. Optional. If not passed, no modification is made. Passing an empty array means clearing. It is mutually exclusive with the Quotas (Token quota configuration) field and cannot be passed at the same time.</p>
        :rtype: list of QuotasDesired
        """
        return self._QuotasDesired

    @QuotasDesired.setter
    def QuotasDesired(self, QuotasDesired):
        self._QuotasDesired = QuotasDesired


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        self._ApiKeyName = params.get("ApiKeyName")
        self._Remark = params.get("Remark")
        self._IpWhitelist = params.get("IpWhitelist")
        if params.get("QuotasDesired") is not None:
            self._QuotasDesired = []
            for item in params.get("QuotasDesired"):
                obj = QuotasDesired()
                obj._deserialize(item)
                self._QuotasDesired.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyInfoResponse(AbstractModel):
    r"""ModifyApiKeyInfo response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyApiKeyStatusRequest(AbstractModel):
    r"""ModifyApiKeyStatus request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID.</p>
        :type ApiKeyId: str
        :param _Platform: <p>Platform type. Value: maas.</p>
        :type Platform: str
        :param _Status: <p>Status. Valid values: enable, disable.</p>
        :type Status: str
        """
        self._ApiKeyId = None
        self._Platform = None
        self._Status = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID.</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>Platform type. Value: maas.</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Status(self):
        r"""<p>Status. Valid values: enable, disable.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyStatusResponse(AbstractModel):
    r"""ModifyApiKeyStatus response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyGlossaryEntriesRequest(AbstractModel):
    r"""ModifyGlossaryEntries request structure.

    """

    def __init__(self):
        r"""
        :param _GlossaryId: Termbase ID. You can obtain it through the DescribeGlossaries API.
        :type GlossaryId: str
        :param _Entries: Terminology entry list. Up to 200 at a time.
        :type Entries: list of ModifyGlossaryEntryInput
        """
        self._GlossaryId = None
        self._Entries = None

    @property
    def GlossaryId(self):
        r"""Termbase ID. You can obtain it through the DescribeGlossaries API.
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Entries(self):
        r"""Terminology entry list. Up to 200 at a time.
        :rtype: list of ModifyGlossaryEntryInput
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = ModifyGlossaryEntryInput()
                obj._deserialize(item)
                self._Entries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGlossaryEntriesResponse(AbstractModel):
    r"""ModifyGlossaryEntries response structure.

    """

    def __init__(self):
        r"""
        :param _Entries: List of terminology entries after modification.
        :type Entries: list of GlossaryEntryItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Entries = None
        self._RequestId = None

    @property
    def Entries(self):
        r"""List of terminology entries after modification.
        :rtype: list of GlossaryEntryItem
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryItem()
                obj._deserialize(item)
                self._Entries.append(obj)
        self._RequestId = params.get("RequestId")


class ModifyGlossaryEntryInput(AbstractModel):
    r"""Modify a terminology entry

    """

    def __init__(self):
        r"""
        :param _EntryId: Term entry ID. You can obtain it through the DescribeGlossaryEntries API.
        :type EntryId: str
        :param _SourceTerm: Terminology of the source language. Maximum length: 1000 characters. If not specified, it remains unchanged.
        :type SourceTerm: str
        :param _TargetTerm: Terminology of the target language. Maximum length: 1000 characters. If not passed, it remains unchanged.
        :type TargetTerm: str
        """
        self._EntryId = None
        self._SourceTerm = None
        self._TargetTerm = None

    @property
    def EntryId(self):
        r"""Term entry ID. You can obtain it through the DescribeGlossaryEntries API.
        :rtype: str
        """
        return self._EntryId

    @EntryId.setter
    def EntryId(self, EntryId):
        self._EntryId = EntryId

    @property
    def SourceTerm(self):
        r"""Terminology of the source language. Maximum length: 1000 characters. If not specified, it remains unchanged.
        :rtype: str
        """
        return self._SourceTerm

    @SourceTerm.setter
    def SourceTerm(self, SourceTerm):
        self._SourceTerm = SourceTerm

    @property
    def TargetTerm(self):
        r"""Terminology of the target language. Maximum length: 1000 characters. If not passed, it remains unchanged.
        :rtype: str
        """
        return self._TargetTerm

    @TargetTerm.setter
    def TargetTerm(self, TargetTerm):
        self._TargetTerm = TargetTerm


    def _deserialize(self, params):
        self._EntryId = params.get("EntryId")
        self._SourceTerm = params.get("SourceTerm")
        self._TargetTerm = params.get("TargetTerm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyTokenPlanApiKeyRequest(AbstractModel):
    r"""ModifyTokenPlanApiKey request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID.</p>
        :type ApiKeyId: str
        :param _AllowedModels: <p>List of available models. If not provided, no modification is made.</p><ul><li><p>If the package type is the enterprise edition professional package:<br>1) Pass in "all": use all models supported by the package.<br>2) Pass in a Model ID: specify a specific model. "all" and specific Model IDs cannot be specified at the same time.</p></li><li><p>If the package type is the enterprise edition lite package, this parameter is not allowed.</p></li></ul>
        :type AllowedModels: list of str
        :param _ExclusiveQuota: <p>Exclusive limit. If not passed, no modification will be made. Measurement units:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :type ExclusiveQuota: int
        :param _TotalQuota: <p>Total credit limit. -1 means unlimited. It must be -1 or greater than or equal to the current ExclusiveQuota of the API Key. If not passed, no modification is made. Measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :type TotalQuota: int
        :param _UseStatus: <p>Whether to enable the API Key. Values: enable (enable), disable (disable). If not passed, no modification is made.</p>
        :type UseStatus: str
        :param _TPM: <p>TPM (Tokens Per Minute) limit. If not passed, no modification will be made. Must be >= 0 and <= the package TPM.</p>
        :type TPM: int
        :param _IpWhitelist: <p>IP allowlist. If not passed, no modification is made. An empty array means clearing (no IP restriction). A non-empty array means overwriting. IPv4 single addresses (for example, 1.2.3.4) and IPv4 CIDR (for example, 10.0.0.0/24) formats are supported, with up to 50 entries. The name must be unique. IPv6 and IP ranges are not supported.</p>
        :type IpWhitelist: list of str
        """
        self._ApiKeyId = None
        self._AllowedModels = None
        self._ExclusiveQuota = None
        self._TotalQuota = None
        self._UseStatus = None
        self._TPM = None
        self._IpWhitelist = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID.</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def AllowedModels(self):
        r"""<p>List of available models. If not provided, no modification is made.</p><ul><li><p>If the package type is the enterprise edition professional package:<br>1) Pass in "all": use all models supported by the package.<br>2) Pass in a Model ID: specify a specific model. "all" and specific Model IDs cannot be specified at the same time.</p></li><li><p>If the package type is the enterprise edition lite package, this parameter is not allowed.</p></li></ul>
        :rtype: list of str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def ExclusiveQuota(self):
        r"""<p>Exclusive limit. If not passed, no modification will be made. Measurement units:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :rtype: int
        """
        return self._ExclusiveQuota

    @ExclusiveQuota.setter
    def ExclusiveQuota(self, ExclusiveQuota):
        self._ExclusiveQuota = ExclusiveQuota

    @property
    def TotalQuota(self):
        r"""<p>Total credit limit. -1 means unlimited. It must be -1 or greater than or equal to the current ExclusiveQuota of the API Key. If not passed, no modification is made. Measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :rtype: int
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def UseStatus(self):
        r"""<p>Whether to enable the API Key. Values: enable (enable), disable (disable). If not passed, no modification is made.</p>
        :rtype: str
        """
        return self._UseStatus

    @UseStatus.setter
    def UseStatus(self, UseStatus):
        self._UseStatus = UseStatus

    @property
    def TPM(self):
        r"""<p>TPM (Tokens Per Minute) limit. If not passed, no modification will be made. Must be >= 0 and <= the package TPM.</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def IpWhitelist(self):
        r"""<p>IP allowlist. If not passed, no modification is made. An empty array means clearing (no IP restriction). A non-empty array means overwriting. IPv4 single addresses (for example, 1.2.3.4) and IPv4 CIDR (for example, 10.0.0.0/24) formats are supported, with up to 50 entries. The name must be unique. IPv6 and IP ranges are not supported.</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._AllowedModels = params.get("AllowedModels")
        self._ExclusiveQuota = params.get("ExclusiveQuota")
        self._TotalQuota = params.get("TotalQuota")
        self._UseStatus = params.get("UseStatus")
        self._TPM = params.get("TPM")
        self._IpWhitelist = params.get("IpWhitelist")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyTokenPlanApiKeyResponse(AbstractModel):
    r"""ModifyTokenPlanApiKey response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyTokenPlanApiKeySecretRequest(AbstractModel):
    r"""ModifyTokenPlanApiKeySecret request structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID. You can obtain it through the DescribeTokenPlanApiKeyList API.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyTokenPlanApiKeySecretResponse(AbstractModel):
    r"""ModifyTokenPlanApiKeySecret response structure.

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID.
        :type ApiKeyId: str
        :param _KeyVersion: Key version after resetting.
        :type KeyVersion: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._KeyVersion = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def KeyVersion(self):
        r"""Key version after resetting.
        :rtype: int
        """
        return self._KeyVersion

    @KeyVersion.setter
    def KeyVersion(self, KeyVersion):
        self._KeyVersion = KeyVersion

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._KeyVersion = params.get("KeyVersion")
        self._RequestId = params.get("RequestId")


class QuotaCreateItem(AbstractModel):
    r"""Token quota configuration item (used when creating an API key)

    """

    def __init__(self):
        r"""
        :param _CycleUnit: <p>Quota cycle. Value: d (by day), m (by month), lifetime (total quota, no reset).</p>
        :type CycleUnit: str
        :param _CycleCredits: <p>Dimensional current quota total amount (number of tokens) cannot be greater than 10 trillion. Use a string to avoid precision loss for large numbers.</p>
        :type CycleCredits: str
        :param _MonthStartDay: <p>Monthly quota start date. Selectable when CycleUnit is m. Value range: 1-31. Default: 1. For shorter months (for example, February), the downstream automatically uses the last day of the month.</p>
        :type MonthStartDay: int
        """
        self._CycleUnit = None
        self._CycleCredits = None
        self._MonthStartDay = None

    @property
    def CycleUnit(self):
        r"""<p>Quota cycle. Value: d (by day), m (by month), lifetime (total quota, no reset).</p>
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def CycleCredits(self):
        r"""<p>Dimensional current quota total amount (number of tokens) cannot be greater than 10 trillion. Use a string to avoid precision loss for large numbers.</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def MonthStartDay(self):
        r"""<p>Monthly quota start date. Selectable when CycleUnit is m. Value range: 1-31. Default: 1. For shorter months (for example, February), the downstream automatically uses the last day of the month.</p>
        :rtype: int
        """
        return self._MonthStartDay

    @MonthStartDay.setter
    def MonthStartDay(self, MonthStartDay):
        self._MonthStartDay = MonthStartDay


    def _deserialize(self, params):
        self._CycleUnit = params.get("CycleUnit")
        self._CycleCredits = params.get("CycleCredits")
        self._MonthStartDay = params.get("MonthStartDay")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuotaInfo(AbstractModel):
    r"""Token quota information

    """

    def __init__(self):
        r"""
        :param _PkgId: Quota package ID.
        :type PkgId: str
        :param _Status: Quota package status. Value: 1 (normal), 3 (exhausted), 4 (terminated).
        :type Status: int
        :param _CycleUnit: Quota cycle. Value: d (by day), m (by month), lifetime (total quota, no reset).
        :type CycleUnit: str
        :param _CycleCredits: Dimensional quota for the current period (total number of tokens). Use a string to avoid precision loss for large numbers.
        :type CycleCredits: str
        :param _CycleUsed: Used amount in the current period for the dimension (number of tokens). Use a string to avoid precision loss for large numbers.
        :type CycleUsed: str
        :param _StartTime: Quota effective start time.
        :type StartTime: str
        :param _ExpireTime: Quota expiration time.
        :type ExpireTime: str
        """
        self._PkgId = None
        self._Status = None
        self._CycleUnit = None
        self._CycleCredits = None
        self._CycleUsed = None
        self._StartTime = None
        self._ExpireTime = None

    @property
    def PkgId(self):
        r"""Quota package ID.
        :rtype: str
        """
        return self._PkgId

    @PkgId.setter
    def PkgId(self, PkgId):
        self._PkgId = PkgId

    @property
    def Status(self):
        r"""Quota package status. Value: 1 (normal), 3 (exhausted), 4 (terminated).
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CycleUnit(self):
        r"""Quota cycle. Value: d (by day), m (by month), lifetime (total quota, no reset).
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def CycleCredits(self):
        r"""Dimensional quota for the current period (total number of tokens). Use a string to avoid precision loss for large numbers.
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def CycleUsed(self):
        r"""Used amount in the current period for the dimension (number of tokens). Use a string to avoid precision loss for large numbers.
        :rtype: str
        """
        return self._CycleUsed

    @CycleUsed.setter
    def CycleUsed(self, CycleUsed):
        self._CycleUsed = CycleUsed

    @property
    def StartTime(self):
        r"""Quota effective start time.
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ExpireTime(self):
        r"""Quota expiration time.
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime


    def _deserialize(self, params):
        self._PkgId = params.get("PkgId")
        self._Status = params.get("Status")
        self._CycleUnit = params.get("CycleUnit")
        self._CycleCredits = params.get("CycleCredits")
        self._CycleUsed = params.get("CycleUsed")
        self._StartTime = params.get("StartTime")
        self._ExpireTime = params.get("ExpireTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuotasDesired(AbstractModel):
    r"""Expected Token quota status

    """

    def __init__(self):
        r"""
        :param _CycleUnit: <p>Quota cycle, required. Value: d (by day), m (by month), lifetime (total quota).</p>
        :type CycleUnit: str
        :param _CycleCredits: <p>Single period limit (number of tokens), required, cannot be greater than 10 trillion. Use a string to avoid precision loss for large numbers. If the same dimension is different from the current one, it is deemed as an upgrade/downgrade.</p>
        :type CycleCredits: str
        :param _MonthStartDay: <p>Monthly quota start date. Selectable when CycleUnit=m, 1-31, default 1. For shorter months (for example, February), the downstream automatically uses the last day of the month. If a monthly quota package already exists, updating the monthly start date is deemed as a period window switch. The old package will be deleted and a new package added, and the cumulative quota will reset</p>
        :type MonthStartDay: int
        """
        self._CycleUnit = None
        self._CycleCredits = None
        self._MonthStartDay = None

    @property
    def CycleUnit(self):
        r"""<p>Quota cycle, required. Value: d (by day), m (by month), lifetime (total quota).</p>
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def CycleCredits(self):
        r"""<p>Single period limit (number of tokens), required, cannot be greater than 10 trillion. Use a string to avoid precision loss for large numbers. If the same dimension is different from the current one, it is deemed as an upgrade/downgrade.</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def MonthStartDay(self):
        r"""<p>Monthly quota start date. Selectable when CycleUnit=m, 1-31, default 1. For shorter months (for example, February), the downstream automatically uses the last day of the month. If a monthly quota package already exists, updating the monthly start date is deemed as a period window switch. The old package will be deleted and a new package added, and the cumulative quota will reset</p>
        :rtype: int
        """
        return self._MonthStartDay

    @MonthStartDay.setter
    def MonthStartDay(self, MonthStartDay):
        self._MonthStartDay = MonthStartDay


    def _deserialize(self, params):
        self._CycleUnit = params.get("CycleUnit")
        self._CycleCredits = params.get("CycleCredits")
        self._MonthStartDay = params.get("MonthStartDay")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RenewTokenPlanTeamOrderRequest(AbstractModel):
    r"""RenewTokenPlanTeamOrder request structure.

    """

    def __init__(self):
        r"""
        :param _TeamId: Package ID. You can obtain it through the DescribeTokenPlanList API.
        :type TeamId: str
        :param _TimeSpan: Renewal duration. Unit: month. Must be greater than 0.
        :type TimeSpan: int
        """
        self._TeamId = None
        self._TimeSpan = None

    @property
    def TeamId(self):
        r"""Package ID. You can obtain it through the DescribeTokenPlanList API.
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def TimeSpan(self):
        r"""Renewal duration. Unit: month. Must be greater than 0.
        :rtype: int
        """
        return self._TimeSpan

    @TimeSpan.setter
    def TimeSpan(self, TimeSpan):
        self._TimeSpan = TimeSpan


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._TimeSpan = params.get("TimeSpan")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RenewTokenPlanTeamOrderResponse(AbstractModel):
    r"""RenewTokenPlanTeamOrder response structure.

    """

    def __init__(self):
        r"""
        :param _BigOrderId: Tencent Cloud order ID. Used to associate all sub-orders under a renewal operation.
        :type BigOrderId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._BigOrderId = None
        self._RequestId = None

    @property
    def BigOrderId(self):
        r"""Tencent Cloud order ID. Used to associate all sub-orders under a renewal operation.
        :rtype: str
        """
        return self._BigOrderId

    @BigOrderId.setter
    def BigOrderId(self, BigOrderId):
        self._BigOrderId = BigOrderId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BigOrderId = params.get("BigOrderId")
        self._RequestId = params.get("RequestId")


class RequestFilter(AbstractModel):
    r"""Filter criteria

    """

    def __init__(self):
        r"""
        :param _Name: Filter field name.
        :type Name: str
        :param _Op: Filter operator. Values: EXACT (exact match), FUZZY (fuzzy matching), NOT (exclusion).
        :type Op: str
        :param _Values: Filter value list. A maximum of 10 supported.
        :type Values: list of str
        """
        self._Name = None
        self._Op = None
        self._Values = None

    @property
    def Name(self):
        r"""Filter field name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Op(self):
        r"""Filter operator. Values: EXACT (exact match), FUZZY (fuzzy matching), NOT (exclusion).
        :rtype: str
        """
        return self._Op

    @Op.setter
    def Op(self, Op):
        self._Op = Op

    @property
    def Values(self):
        r"""Filter value list. A maximum of 10 supported.
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Op = params.get("Op")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RequestSort(AbstractModel):
    r"""Sort criteria

    """

    def __init__(self):
        r"""
        :param _Name: Sorting field name.
        :type Name: str
        :param _Order: Sorting order. Value: `ASC` (ascending) or `DESC` (descending).
        :type Order: str
        """
        self._Name = None
        self._Order = None

    @property
    def Name(self):
        r"""Sorting field name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Order(self):
        r"""Sorting order. Value: `ASC` (ascending) or `DESC` (descending).
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Order = params.get("Order")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SubPackageBalance(AbstractModel):
    r"""API Key limit and usage information

    """

    def __init__(self):
        r"""
        :param _ExclusiveQuota: <p>Exclusive limit. Measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :type ExclusiveQuota: str
        :param _ExclusiveUsed: <p>Used amount of the dedicated limit. The measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is lite, the measurement unit is token.</li></ul>
        :type ExclusiveUsed: str
        :param _ExclusiveRemain: <p>Remaining exclusive quota. Units are as follows:</p><ul><li>For the Professional package type, the unit is points;</li><li>For the Light package type, the unit is tokens.</li></ul>
        :type ExclusiveRemain: str
        :param _SharedQuota: <p>Shared quota limit. -1 means unlimited. Measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :type SharedQuota: str
        :param _SharedUsed: <p>Used amount of the shared quota. The measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is lite, the measurement unit is token.</li></ul>
        :type SharedUsed: str
        :param _SharedRemain: <p>Remaining shared quota. Units are as follows:</p><ul><li>For the Professional package type, the unit is points;</li><li>For the Light package type, the unit is tokens.</li></ul>
        :type SharedRemain: str
        :param _TotalUsed: <p>Total used capacity in the current cycle: exclusive_used + shared_used + overflow_used</p>
        :type TotalUsed: str
        :param _Status: <p>API Key quota package status. Value: 0 (normal), 1 (exhausted).</p>
        :type Status: int
        """
        self._ExclusiveQuota = None
        self._ExclusiveUsed = None
        self._ExclusiveRemain = None
        self._SharedQuota = None
        self._SharedUsed = None
        self._SharedRemain = None
        self._TotalUsed = None
        self._Status = None

    @property
    def ExclusiveQuota(self):
        r"""<p>Exclusive limit. Measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :rtype: str
        """
        return self._ExclusiveQuota

    @ExclusiveQuota.setter
    def ExclusiveQuota(self, ExclusiveQuota):
        self._ExclusiveQuota = ExclusiveQuota

    @property
    def ExclusiveUsed(self):
        r"""<p>Used amount of the dedicated limit. The measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is lite, the measurement unit is token.</li></ul>
        :rtype: str
        """
        return self._ExclusiveUsed

    @ExclusiveUsed.setter
    def ExclusiveUsed(self, ExclusiveUsed):
        self._ExclusiveUsed = ExclusiveUsed

    @property
    def ExclusiveRemain(self):
        r"""<p>Remaining exclusive quota. Units are as follows:</p><ul><li>For the Professional package type, the unit is points;</li><li>For the Light package type, the unit is tokens.</li></ul>
        :rtype: str
        """
        return self._ExclusiveRemain

    @ExclusiveRemain.setter
    def ExclusiveRemain(self, ExclusiveRemain):
        self._ExclusiveRemain = ExclusiveRemain

    @property
    def SharedQuota(self):
        r"""<p>Shared quota limit. -1 means unlimited. Measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is enterprise-auto, the measurement unit is token.</li></ul>
        :rtype: str
        """
        return self._SharedQuota

    @SharedQuota.setter
    def SharedQuota(self, SharedQuota):
        self._SharedQuota = SharedQuota

    @property
    def SharedUsed(self):
        r"""<p>Used amount of the shared quota. The measurement units are as follows:</p><ul><li>If the package type is professional, the measurement unit is point;</li><li>If the package type is lite, the measurement unit is token.</li></ul>
        :rtype: str
        """
        return self._SharedUsed

    @SharedUsed.setter
    def SharedUsed(self, SharedUsed):
        self._SharedUsed = SharedUsed

    @property
    def SharedRemain(self):
        r"""<p>Remaining shared quota. Units are as follows:</p><ul><li>For the Professional package type, the unit is points;</li><li>For the Light package type, the unit is tokens.</li></ul>
        :rtype: str
        """
        return self._SharedRemain

    @SharedRemain.setter
    def SharedRemain(self, SharedRemain):
        self._SharedRemain = SharedRemain

    @property
    def TotalUsed(self):
        r"""<p>Total used capacity in the current cycle: exclusive_used + shared_used + overflow_used</p>
        :rtype: str
        """
        return self._TotalUsed

    @TotalUsed.setter
    def TotalUsed(self, TotalUsed):
        self._TotalUsed = TotalUsed

    @property
    def Status(self):
        r"""<p>API Key quota package status. Value: 0 (normal), 1 (exhausted).</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ExclusiveQuota = params.get("ExclusiveQuota")
        self._ExclusiveUsed = params.get("ExclusiveUsed")
        self._ExclusiveRemain = params.get("ExclusiveRemain")
        self._SharedQuota = params.get("SharedQuota")
        self._SharedUsed = params.get("SharedUsed")
        self._SharedRemain = params.get("SharedRemain")
        self._TotalUsed = params.get("TotalUsed")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanApiKeyInfo(AbstractModel):
    r"""Token Plan API Key details

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID.
        :type ApiKeyId: str
        :param _ApiKey: API Key secret key value (masked).
        :type ApiKey: str
        :param _Name: API Key name.
        :type Name: str
        :param _TeamId: Bundle ID.
        :type TeamId: str
        :param _AppId: Account APP ID.
        :type AppId: str
        :param _Uin: Main account UIN.
        :type Uin: str
        :param _AllowedModels: API Key available model list (JSON array string).
        :type AllowedModels: str
        :param _Status: Whether the API Key is available. Values: enable (enable), disable (disable).
        :type Status: str
        :param _StopReason: Reason for disabling the API Key. Valid values: NORMAL (normal, default value), QUOTA_EXHAUSTED (API Key quota package exhausted), ABNORMAL (exception, human intervention required)
        :type StopReason: str
        :param _UseStatus: User-side switch. Valid values: enable, disable.
        :type UseStatus: str
        :param _KeyVersion: Key version.
        :type KeyVersion: int
        :param _LastRotatedAt: Last reset time (ISO 8601).
        :type LastRotatedAt: str
        :param _Creator: Creator. If it is created by a sub-account, this value is the sub-account UIN.
        :type Creator: str
        :param _CreatedAt: Creation time.
        :type CreatedAt: str
        :param _UpdatedAt: Update time.
        :type UpdatedAt: str
        :param _TPM: TPM limit (Tokens Per Minute).
        :type TPM: int
        :param _ProductType: Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package)
        :type ProductType: str
        """
        self._ApiKeyId = None
        self._ApiKey = None
        self._Name = None
        self._TeamId = None
        self._AppId = None
        self._Uin = None
        self._AllowedModels = None
        self._Status = None
        self._StopReason = None
        self._UseStatus = None
        self._KeyVersion = None
        self._LastRotatedAt = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._TPM = None
        self._ProductType = None

    @property
    def ApiKeyId(self):
        r"""API Key ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""API Key secret key value (masked).
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Name(self):
        r"""API Key name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TeamId(self):
        r"""Bundle ID.
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def AppId(self):
        r"""Account APP ID.
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""Main account UIN.
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def AllowedModels(self):
        r"""API Key available model list (JSON array string).
        :rtype: str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def Status(self):
        r"""Whether the API Key is available. Values: enable (enable), disable (disable).
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""Reason for disabling the API Key. Valid values: NORMAL (normal, default value), QUOTA_EXHAUSTED (API Key quota package exhausted), ABNORMAL (exception, human intervention required)
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def UseStatus(self):
        r"""User-side switch. Valid values: enable, disable.
        :rtype: str
        """
        return self._UseStatus

    @UseStatus.setter
    def UseStatus(self, UseStatus):
        self._UseStatus = UseStatus

    @property
    def KeyVersion(self):
        r"""Key version.
        :rtype: int
        """
        return self._KeyVersion

    @KeyVersion.setter
    def KeyVersion(self, KeyVersion):
        self._KeyVersion = KeyVersion

    @property
    def LastRotatedAt(self):
        r"""Last reset time (ISO 8601).
        :rtype: str
        """
        return self._LastRotatedAt

    @LastRotatedAt.setter
    def LastRotatedAt(self, LastRotatedAt):
        self._LastRotatedAt = LastRotatedAt

    @property
    def Creator(self):
        r"""Creator. If it is created by a sub-account, this value is the sub-account UIN.
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""Creation time.
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""Update time.
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def TPM(self):
        r"""TPM limit (Tokens Per Minute).
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def ProductType(self):
        r"""Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package)
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        self._Name = params.get("Name")
        self._TeamId = params.get("TeamId")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._AllowedModels = params.get("AllowedModels")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._UseStatus = params.get("UseStatus")
        self._KeyVersion = params.get("KeyVersion")
        self._LastRotatedAt = params.get("LastRotatedAt")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        self._TPM = params.get("TPM")
        self._ProductType = params.get("ProductType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanApiKeyListItem(AbstractModel):
    r"""Token Plan API Key list item

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID.
        :type ApiKeyId: str
        :param _ApiKey: API Key secret key value (masking).
        :type ApiKey: str
        :param _Name: API Key name.
        :type Name: str
        :param _TeamId: Bundle ID
        :type TeamId: str
        :param _AppId: Account APP ID.
        :type AppId: str
        :param _Uin: Main account UIN. Maximum 128 characters.
        :type Uin: str
        :param _AllowedModels: API Key available model list (JSON array string).
        :type AllowedModels: str
        :param _Status: Whether the API Key is available. Values: enable (enable), disable (disable).
        :type Status: str
        :param _StopReason: Reason for disabling the API Key. Value: NORMAL (normal, default value), QUOTA_EXHAUSTED (API Key quota package exhausted), ABNORMAL (abnormal, requires human intervention)
        :type StopReason: str
        :param _UseStatus: User-side switch. Valid values: enable, disable.
        :type UseStatus: str
        :param _KeyVersion: Key version.
        :type KeyVersion: int
        :param _LastRotatedAt: Last reset time (ISO 8601).
        :type LastRotatedAt: str
        :param _Creator: Creator. If it is created by a sub-account, this value is the sub-account UIN.
        :type Creator: str
        :param _CreatedAt: Creation time.
        :type CreatedAt: str
        :param _UpdatedAt: Update time.
        :type UpdatedAt: str
        :param _Balance: API Key limit usage information
        :type Balance: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        :param _ProductType: Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package).
        :type ProductType: str
        """
        self._ApiKeyId = None
        self._ApiKey = None
        self._Name = None
        self._TeamId = None
        self._AppId = None
        self._Uin = None
        self._AllowedModels = None
        self._Status = None
        self._StopReason = None
        self._UseStatus = None
        self._KeyVersion = None
        self._LastRotatedAt = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._Balance = None
        self._ProductType = None

    @property
    def ApiKeyId(self):
        r"""API Key ID.
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""API Key secret key value (masking).
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Name(self):
        r"""API Key name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TeamId(self):
        r"""Bundle ID
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def AppId(self):
        r"""Account APP ID.
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""Main account UIN. Maximum 128 characters.
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def AllowedModels(self):
        r"""API Key available model list (JSON array string).
        :rtype: str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def Status(self):
        r"""Whether the API Key is available. Values: enable (enable), disable (disable).
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""Reason for disabling the API Key. Value: NORMAL (normal, default value), QUOTA_EXHAUSTED (API Key quota package exhausted), ABNORMAL (abnormal, requires human intervention)
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def UseStatus(self):
        r"""User-side switch. Valid values: enable, disable.
        :rtype: str
        """
        return self._UseStatus

    @UseStatus.setter
    def UseStatus(self, UseStatus):
        self._UseStatus = UseStatus

    @property
    def KeyVersion(self):
        r"""Key version.
        :rtype: int
        """
        return self._KeyVersion

    @KeyVersion.setter
    def KeyVersion(self, KeyVersion):
        self._KeyVersion = KeyVersion

    @property
    def LastRotatedAt(self):
        r"""Last reset time (ISO 8601).
        :rtype: str
        """
        return self._LastRotatedAt

    @LastRotatedAt.setter
    def LastRotatedAt(self, LastRotatedAt):
        self._LastRotatedAt = LastRotatedAt

    @property
    def Creator(self):
        r"""Creator. If it is created by a sub-account, this value is the sub-account UIN.
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""Creation time.
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""Update time.
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def Balance(self):
        r"""API Key limit usage information
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        """
        return self._Balance

    @Balance.setter
    def Balance(self, Balance):
        self._Balance = Balance

    @property
    def ProductType(self):
        r"""Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package).
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        self._Name = params.get("Name")
        self._TeamId = params.get("TeamId")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._AllowedModels = params.get("AllowedModels")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._UseStatus = params.get("UseStatus")
        self._KeyVersion = params.get("KeyVersion")
        self._LastRotatedAt = params.get("LastRotatedAt")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        if params.get("Balance") is not None:
            self._Balance = SubPackageBalance()
            self._Balance._deserialize(params.get("Balance"))
        self._ProductType = params.get("ProductType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanListItem(AbstractModel):
    r"""Token Plan package option

    """

    def __init__(self):
        r"""
        :param _TeamId: <p>Package ID.</p>
        :type TeamId: str
        :param _ProductType: <p>Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package)</p>
        :type ProductType: str
        :param _Name: <p>Package name. Maximum 128 characters.</p>
        :type Name: str
        :param _AppId: <p>Account APP ID.</p>
        :type AppId: str
        :param _Uin: <p>Main account UIN.</p>
        :type Uin: str
        :param _Status: <p>Package status. Valid values: enable, disable.</p>
        :type Status: str
        :param _StopReason: <p>Reason for package disablement. Value: NORMAL, ISOLATED, FROZEN, EXHAUSTED, DESTROYED</p>
        :type StopReason: str
        :param _ApiKeyMax: <p>Maximum number of API Keys that can be created.</p>
        :type ApiKeyMax: int
        :param _ApiKeyCount: <p>Number of API Keys currently created</p>
        :type ApiKeyCount: int
        :param _PrepayResourceID: <p>Cloud billing prepaid resource package ID.</p>
        :type PrepayResourceID: str
        :param _Creator: <p>Creator. If the package is created by a sub-account, this value is the sub-account UIN.</p>
        :type Creator: str
        :param _CreatedAt: <p>Creation time.</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>Update time.</p>
        :type UpdatedAt: str
        :param _PackageInfo: <p>Basic information of the package.</p>
        :type PackageInfo: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        :param _AutoRenewFlag: <p>Whether to enable auto-renewal. Value: 0 (not enabled), 1 (enabled)</p>
        :type AutoRenewFlag: int
        """
        self._TeamId = None
        self._ProductType = None
        self._Name = None
        self._AppId = None
        self._Uin = None
        self._Status = None
        self._StopReason = None
        self._ApiKeyMax = None
        self._ApiKeyCount = None
        self._PrepayResourceID = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._PackageInfo = None
        self._AutoRenewFlag = None

    @property
    def TeamId(self):
        r"""<p>Package ID.</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def ProductType(self):
        r"""<p>Package type. Values: enterprise (Enterprise Professional package), enterprise-auto (Enterprise Light package)</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def Name(self):
        r"""<p>Package name. Maximum 128 characters.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AppId(self):
        r"""<p>Account APP ID.</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>Main account UIN.</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def Status(self):
        r"""<p>Package status. Valid values: enable, disable.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""<p>Reason for package disablement. Value: NORMAL, ISOLATED, FROZEN, EXHAUSTED, DESTROYED</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def ApiKeyMax(self):
        r"""<p>Maximum number of API Keys that can be created.</p>
        :rtype: int
        """
        return self._ApiKeyMax

    @ApiKeyMax.setter
    def ApiKeyMax(self, ApiKeyMax):
        self._ApiKeyMax = ApiKeyMax

    @property
    def ApiKeyCount(self):
        r"""<p>Number of API Keys currently created</p>
        :rtype: int
        """
        return self._ApiKeyCount

    @ApiKeyCount.setter
    def ApiKeyCount(self, ApiKeyCount):
        self._ApiKeyCount = ApiKeyCount

    @property
    def PrepayResourceID(self):
        r"""<p>Cloud billing prepaid resource package ID.</p>
        :rtype: str
        """
        return self._PrepayResourceID

    @PrepayResourceID.setter
    def PrepayResourceID(self, PrepayResourceID):
        self._PrepayResourceID = PrepayResourceID

    @property
    def Creator(self):
        r"""<p>Creator. If the package is created by a sub-account, this value is the sub-account UIN.</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>Update time.</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def PackageInfo(self):
        r"""<p>Basic information of the package.</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        """
        return self._PackageInfo

    @PackageInfo.setter
    def PackageInfo(self, PackageInfo):
        self._PackageInfo = PackageInfo

    @property
    def AutoRenewFlag(self):
        r"""<p>Whether to enable auto-renewal. Value: 0 (not enabled), 1 (enabled)</p>
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._ProductType = params.get("ProductType")
        self._Name = params.get("Name")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._ApiKeyMax = params.get("ApiKeyMax")
        self._ApiKeyCount = params.get("ApiKeyCount")
        self._PrepayResourceID = params.get("PrepayResourceID")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        if params.get("PackageInfo") is not None:
            self._PackageInfo = TokenPlanPackageInfo()
            self._PackageInfo._deserialize(params.get("PackageInfo"))
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanPackageInfo(AbstractModel):
    r"""Main limit package info

    """

    def __init__(self):
        r"""
        :param _TotalQuota: Total quota. The unit varies by package type: credits (Enterprise Edition Professional), tokens (Enterprise Edition auto).
        :type TotalQuota: str
        :param _TotalUsed: Total used quota. The unit varies by package type: credits (enterprise edition professional package), tokens (enterprise edition auto package)
        :type TotalUsed: str
        :param _TotalCycles: Total number of periods.
        :type TotalCycles: int
        :param _CycleUnit: Period unit. Value: month
        :type CycleUnit: str
        :param _StartTime: Package effective time.
        :type StartTime: str
        :param _ExpireTime: Package expiration time.
        :type ExpireTime: str
        :param _ExclusiveAllocated: Allocated quota for dedicated pool. The unit varies by package type: credits (enterprise edition professional package), tokens (enterprise edition auto package)
        :type ExclusiveAllocated: str
        :param _ExclusiveUsed: Used credit of the dedicated pool. The unit varies based on the package type: credits for the enterprise professional package, and tokens for the enterprise auto package.
        :type ExclusiveUsed: str
        :param _SharedPool: Total shared pool quota. The measurement unit varies based on the package type: credits (enterprise edition professional package), tokens (enterprise edition auto package).
        :type SharedPool: str
        :param _SharedUsed: Shared used credit. The unit varies by package type: credits (enterprise edition professional package), tokens (enterprise edition auto package)
        :type SharedUsed: str
        :param _CycleQuota: Current quota. The unit is determined by the package type: credits for the Enterprise Professional package and tokens for the Enterprise auto package.
        :type CycleQuota: str
        :param _CurrentCycle: Current cycle.
        :type CurrentCycle: int
        :param _RemainCycles: Remaining cycle.
        :type RemainCycles: int
        """
        self._TotalQuota = None
        self._TotalUsed = None
        self._TotalCycles = None
        self._CycleUnit = None
        self._StartTime = None
        self._ExpireTime = None
        self._ExclusiveAllocated = None
        self._ExclusiveUsed = None
        self._SharedPool = None
        self._SharedUsed = None
        self._CycleQuota = None
        self._CurrentCycle = None
        self._RemainCycles = None

    @property
    def TotalQuota(self):
        r"""Total quota. The unit varies by package type: credits (Enterprise Edition Professional), tokens (Enterprise Edition auto).
        :rtype: str
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def TotalUsed(self):
        r"""Total used quota. The unit varies by package type: credits (enterprise edition professional package), tokens (enterprise edition auto package)
        :rtype: str
        """
        return self._TotalUsed

    @TotalUsed.setter
    def TotalUsed(self, TotalUsed):
        self._TotalUsed = TotalUsed

    @property
    def TotalCycles(self):
        r"""Total number of periods.
        :rtype: int
        """
        return self._TotalCycles

    @TotalCycles.setter
    def TotalCycles(self, TotalCycles):
        self._TotalCycles = TotalCycles

    @property
    def CycleUnit(self):
        r"""Period unit. Value: month
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def StartTime(self):
        r"""Package effective time.
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ExpireTime(self):
        r"""Package expiration time.
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def ExclusiveAllocated(self):
        r"""Allocated quota for dedicated pool. The unit varies by package type: credits (enterprise edition professional package), tokens (enterprise edition auto package)
        :rtype: str
        """
        return self._ExclusiveAllocated

    @ExclusiveAllocated.setter
    def ExclusiveAllocated(self, ExclusiveAllocated):
        self._ExclusiveAllocated = ExclusiveAllocated

    @property
    def ExclusiveUsed(self):
        r"""Used credit of the dedicated pool. The unit varies based on the package type: credits for the enterprise professional package, and tokens for the enterprise auto package.
        :rtype: str
        """
        return self._ExclusiveUsed

    @ExclusiveUsed.setter
    def ExclusiveUsed(self, ExclusiveUsed):
        self._ExclusiveUsed = ExclusiveUsed

    @property
    def SharedPool(self):
        r"""Total shared pool quota. The measurement unit varies based on the package type: credits (enterprise edition professional package), tokens (enterprise edition auto package).
        :rtype: str
        """
        return self._SharedPool

    @SharedPool.setter
    def SharedPool(self, SharedPool):
        self._SharedPool = SharedPool

    @property
    def SharedUsed(self):
        r"""Shared used credit. The unit varies by package type: credits (enterprise edition professional package), tokens (enterprise edition auto package)
        :rtype: str
        """
        return self._SharedUsed

    @SharedUsed.setter
    def SharedUsed(self, SharedUsed):
        self._SharedUsed = SharedUsed

    @property
    def CycleQuota(self):
        r"""Current quota. The unit is determined by the package type: credits for the Enterprise Professional package and tokens for the Enterprise auto package.
        :rtype: str
        """
        return self._CycleQuota

    @CycleQuota.setter
    def CycleQuota(self, CycleQuota):
        self._CycleQuota = CycleQuota

    @property
    def CurrentCycle(self):
        r"""Current cycle.
        :rtype: int
        """
        return self._CurrentCycle

    @CurrentCycle.setter
    def CurrentCycle(self, CurrentCycle):
        self._CurrentCycle = CurrentCycle

    @property
    def RemainCycles(self):
        r"""Remaining cycle.
        :rtype: int
        """
        return self._RemainCycles

    @RemainCycles.setter
    def RemainCycles(self, RemainCycles):
        self._RemainCycles = RemainCycles


    def _deserialize(self, params):
        self._TotalQuota = params.get("TotalQuota")
        self._TotalUsed = params.get("TotalUsed")
        self._TotalCycles = params.get("TotalCycles")
        self._CycleUnit = params.get("CycleUnit")
        self._StartTime = params.get("StartTime")
        self._ExpireTime = params.get("ExpireTime")
        self._ExclusiveAllocated = params.get("ExclusiveAllocated")
        self._ExclusiveUsed = params.get("ExclusiveUsed")
        self._SharedPool = params.get("SharedPool")
        self._SharedUsed = params.get("SharedUsed")
        self._CycleQuota = params.get("CycleQuota")
        self._CurrentCycle = params.get("CurrentCycle")
        self._RemainCycles = params.get("RemainCycles")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenSummary(AbstractModel):
    r"""Main package Token summary

    """

    def __init__(self):
        r"""
        :param _CycleSeq: Package serial number of the current billing cycle
        :type CycleSeq: int
        :param _CycleStartTime: Package billing cycle start time (RFC3339)
        :type CycleStartTime: str
        :param _CycleEndTime: Package billing cycle end time (RFC3339)
        :type CycleEndTime: str
        :param _BillingItems: Summary list of tokens grouped by billing item
        :type BillingItems: list of TokenSummaryBillingItem
        """
        self._CycleSeq = None
        self._CycleStartTime = None
        self._CycleEndTime = None
        self._BillingItems = None

    @property
    def CycleSeq(self):
        r"""Package serial number of the current billing cycle
        :rtype: int
        """
        return self._CycleSeq

    @CycleSeq.setter
    def CycleSeq(self, CycleSeq):
        self._CycleSeq = CycleSeq

    @property
    def CycleStartTime(self):
        r"""Package billing cycle start time (RFC3339)
        :rtype: str
        """
        return self._CycleStartTime

    @CycleStartTime.setter
    def CycleStartTime(self, CycleStartTime):
        self._CycleStartTime = CycleStartTime

    @property
    def CycleEndTime(self):
        r"""Package billing cycle end time (RFC3339)
        :rtype: str
        """
        return self._CycleEndTime

    @CycleEndTime.setter
    def CycleEndTime(self, CycleEndTime):
        self._CycleEndTime = CycleEndTime

    @property
    def BillingItems(self):
        r"""Summary list of tokens grouped by billing item
        :rtype: list of TokenSummaryBillingItem
        """
        return self._BillingItems

    @BillingItems.setter
    def BillingItems(self, BillingItems):
        self._BillingItems = BillingItems


    def _deserialize(self, params):
        self._CycleSeq = params.get("CycleSeq")
        self._CycleStartTime = params.get("CycleStartTime")
        self._CycleEndTime = params.get("CycleEndTime")
        if params.get("BillingItems") is not None:
            self._BillingItems = []
            for item in params.get("BillingItems"):
                obj = TokenSummaryBillingItem()
                obj._deserialize(item)
                self._BillingItems.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenSummaryBillingItem(AbstractModel):
    r"""Billing item for Token aggregation

    """

    def __init__(self):
        r"""
        :param _BillingItem: Billing item. Values: input (input Token), output (output Token), cache (cache Token), call_count (call count).
        :type BillingItem: str
        :param _TotalQty: Aggregated raw usage of this billing item during a period. Unit: tokens.
        :type TotalQty: int
        """
        self._BillingItem = None
        self._TotalQty = None

    @property
    def BillingItem(self):
        r"""Billing item. Values: input (input Token), output (output Token), cache (cache Token), call_count (call count).
        :rtype: str
        """
        return self._BillingItem

    @BillingItem.setter
    def BillingItem(self, BillingItem):
        self._BillingItem = BillingItem

    @property
    def TotalQty(self):
        r"""Aggregated raw usage of this billing item during a period. Unit: tokens.
        :rtype: int
        """
        return self._TotalQty

    @TotalQty.setter
    def TotalQty(self, TotalQty):
        self._TotalQty = TotalQty


    def _deserialize(self, params):
        self._BillingItem = params.get("BillingItem")
        self._TotalQty = params.get("TotalQty")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpgradeTokenPlanTeamOrderRequest(AbstractModel):
    r"""UpgradeTokenPlanTeamOrder request structure.

    """

    def __init__(self):
        r"""
        :param _TeamId: Package ID. You can obtain it through the DescribeTokenPlanList API.
        :type TeamId: str
        :param _NewCreditOrToken: Limit of the new specification after upgrade. For the enterprise package type, it refers to the point limit. For the enterprise-auto package type, it refers to the Token count. Must be greater than the current limit.
        :type NewCreditOrToken: int
        """
        self._TeamId = None
        self._NewCreditOrToken = None

    @property
    def TeamId(self):
        r"""Package ID. You can obtain it through the DescribeTokenPlanList API.
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def NewCreditOrToken(self):
        r"""Limit of the new specification after upgrade. For the enterprise package type, it refers to the point limit. For the enterprise-auto package type, it refers to the Token count. Must be greater than the current limit.
        :rtype: int
        """
        return self._NewCreditOrToken

    @NewCreditOrToken.setter
    def NewCreditOrToken(self, NewCreditOrToken):
        self._NewCreditOrToken = NewCreditOrToken


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._NewCreditOrToken = params.get("NewCreditOrToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpgradeTokenPlanTeamOrderResponse(AbstractModel):
    r"""UpgradeTokenPlanTeamOrder response structure.

    """

    def __init__(self):
        r"""
        :param _BigOrderId: Tencent Cloud order ID. Used to associate all sub-orders under an upgrade operation.
        :type BigOrderId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._BigOrderId = None
        self._RequestId = None

    @property
    def BigOrderId(self):
        r"""Tencent Cloud order ID. Used to associate all sub-orders under an upgrade operation.
        :rtype: str
        """
        return self._BigOrderId

    @BigOrderId.setter
    def BigOrderId(self, BigOrderId):
        self._BigOrderId = BigOrderId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BigOrderId = params.get("BigOrderId")
        self._RequestId = params.get("RequestId")


class UsageRankItem(AbstractModel):
    r"""Usage item of an individual object in the ranking list, including the object identifier, statistical values within a time period (Stats), and a list of time series points within a time period (Series, returned only when ShowAll=false).

    """

    def __init__(self):
        r"""
        :param _Rank: Global ranking (starting from 1). In pagination scenarios, this is still the position in the full sorting order, not the serial number within the page.
        :type Rank: int
        :param _Key: Object identifier. The apikey dimension is the APIKey ID; the endpoint dimension is the access point; the model dimension is the model name.
        :type Key: str
        :param _Name: Display name of the object. In the apikey dimension, return the APIKey name (deleted APIKeys retain their original names);
Key whose endpoint and model dimensions are equal.
        :type Name: str
        :param _Stats: Statistical value within a time period
        :type Stats: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        :param _Series: List of time series points within a time period
        :type Series: :class:`tencentcloud.tokenhub.v20260322.models.UsageSeries`
        """
        self._Rank = None
        self._Key = None
        self._Name = None
        self._Stats = None
        self._Series = None

    @property
    def Rank(self):
        r"""Global ranking (starting from 1). In pagination scenarios, this is still the position in the full sorting order, not the serial number within the page.
        :rtype: int
        """
        return self._Rank

    @Rank.setter
    def Rank(self, Rank):
        self._Rank = Rank

    @property
    def Key(self):
        r"""Object identifier. The apikey dimension is the APIKey ID; the endpoint dimension is the access point; the model dimension is the model name.
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Name(self):
        r"""Display name of the object. In the apikey dimension, return the APIKey name (deleted APIKeys retain their original names);
Key whose endpoint and model dimensions are equal.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Stats(self):
        r"""Statistical value within a time period
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        """
        return self._Stats

    @Stats.setter
    def Stats(self, Stats):
        self._Stats = Stats

    @property
    def Series(self):
        r"""List of time series points within a time period
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageSeries`
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series


    def _deserialize(self, params):
        self._Rank = params.get("Rank")
        self._Key = params.get("Key")
        self._Name = params.get("Name")
        if params.get("Stats") is not None:
            self._Stats = UsageStats()
            self._Stats._deserialize(params.get("Stats"))
        if params.get("Series") is not None:
            self._Series = UsageSeries()
            self._Series._deserialize(params.get("Series"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UsageSeries(AbstractModel):
    r"""List of time series points within the usage time period (indexed by metric key). It is a JSON array in string form. The array length matches the response Timestamps, and null is used where there is no data point. The specific keys included are determined by the response MetricKeys.

    """

    def __init__(self):
        r"""
        :param _TotalToken: <p>[tokens / apikey_usage family] Total token amount within a time period in JSON string form, for example <code>&quot;[12,null,15]&quot;</code>.</p>
        :type TotalToken: str
        :param _InputTotalToken: <p>[tokens / apikey_usage family] Token input amount within a time period in JSON string form, for example <code>&quot;[7,null,9]&quot;</code>.</p>
        :type InputTotalToken: str
        :param _OutputTotalToken: <p>[tokens / apikey_usage family] Output token amount within a time period in JSON string form, for example <code>&quot;[5,null,6]&quot;</code>.</p>
        :type OutputTotalToken: str
        :param _CacheTotalToken: <p>[tokens / apikey_usage family] Read cache token amount within a time period in JSON string form, for example <code>&quot;[5,null,6]&quot;</code>.</p>
        :type CacheTotalToken: str
        :param _SearchRequestCount: <p>Usage of search requests in JSON string form within a time period, for example, <code>&quot;[5,null,6]&quot;</code>.</p>
        :type SearchRequestCount: str
        :param _SearchCount: <p>Usage of search engine call count in JSON string form within a time period, for example, <code>&quot;[5,null,6]&quot;</code>.</p>
        :type SearchCount: str
        :param _RequestCount: <p>[apikey_usage family] Request count within a time period in JSON string form, for example <code>&quot;[12,null,15]&quot;</code>.</p>
        :type RequestCount: str
        :param _RequestFailCount: <p>[apikey_usage family] Failed requests within a time period in JSON string form, for example &quot;[12,null,15]&quot;.</p>
        :type RequestFailCount: str
        """
        self._TotalToken = None
        self._InputTotalToken = None
        self._OutputTotalToken = None
        self._CacheTotalToken = None
        self._SearchRequestCount = None
        self._SearchCount = None
        self._RequestCount = None
        self._RequestFailCount = None

    @property
    def TotalToken(self):
        r"""<p>[tokens / apikey_usage family] Total token amount within a time period in JSON string form, for example <code>&quot;[12,null,15]&quot;</code>.</p>
        :rtype: str
        """
        return self._TotalToken

    @TotalToken.setter
    def TotalToken(self, TotalToken):
        self._TotalToken = TotalToken

    @property
    def InputTotalToken(self):
        r"""<p>[tokens / apikey_usage family] Token input amount within a time period in JSON string form, for example <code>&quot;[7,null,9]&quot;</code>.</p>
        :rtype: str
        """
        return self._InputTotalToken

    @InputTotalToken.setter
    def InputTotalToken(self, InputTotalToken):
        self._InputTotalToken = InputTotalToken

    @property
    def OutputTotalToken(self):
        r"""<p>[tokens / apikey_usage family] Output token amount within a time period in JSON string form, for example <code>&quot;[5,null,6]&quot;</code>.</p>
        :rtype: str
        """
        return self._OutputTotalToken

    @OutputTotalToken.setter
    def OutputTotalToken(self, OutputTotalToken):
        self._OutputTotalToken = OutputTotalToken

    @property
    def CacheTotalToken(self):
        r"""<p>[tokens / apikey_usage family] Read cache token amount within a time period in JSON string form, for example <code>&quot;[5,null,6]&quot;</code>.</p>
        :rtype: str
        """
        return self._CacheTotalToken

    @CacheTotalToken.setter
    def CacheTotalToken(self, CacheTotalToken):
        self._CacheTotalToken = CacheTotalToken

    @property
    def SearchRequestCount(self):
        r"""<p>Usage of search requests in JSON string form within a time period, for example, <code>&quot;[5,null,6]&quot;</code>.</p>
        :rtype: str
        """
        return self._SearchRequestCount

    @SearchRequestCount.setter
    def SearchRequestCount(self, SearchRequestCount):
        self._SearchRequestCount = SearchRequestCount

    @property
    def SearchCount(self):
        r"""<p>Usage of search engine call count in JSON string form within a time period, for example, <code>&quot;[5,null,6]&quot;</code>.</p>
        :rtype: str
        """
        return self._SearchCount

    @SearchCount.setter
    def SearchCount(self, SearchCount):
        self._SearchCount = SearchCount

    @property
    def RequestCount(self):
        r"""<p>[apikey_usage family] Request count within a time period in JSON string form, for example <code>&quot;[12,null,15]&quot;</code>.</p>
        :rtype: str
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount

    @property
    def RequestFailCount(self):
        r"""<p>[apikey_usage family] Failed requests within a time period in JSON string form, for example &quot;[12,null,15]&quot;.</p>
        :rtype: str
        """
        return self._RequestFailCount

    @RequestFailCount.setter
    def RequestFailCount(self, RequestFailCount):
        self._RequestFailCount = RequestFailCount


    def _deserialize(self, params):
        self._TotalToken = params.get("TotalToken")
        self._InputTotalToken = params.get("InputTotalToken")
        self._OutputTotalToken = params.get("OutputTotalToken")
        self._CacheTotalToken = params.get("CacheTotalToken")
        self._SearchRequestCount = params.get("SearchRequestCount")
        self._SearchCount = params.get("SearchCount")
        self._RequestCount = params.get("RequestCount")
        self._RequestFailCount = params.get("RequestFailCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UsageStats(AbstractModel):
    r"""Statistics aggregated value within a time period. The actual return value is based on `MetricKeys`. See the top-level `MetricKeys` field in the response.

    """

    def __init__(self):
        r"""
        :param _TotalToken: <p>[tokens / apikey_usage family] Total tokens within a time period.</p>
        :type TotalToken: int
        :param _InputTotalToken: <p>[tokens / apikey_usage family] Total input tokens within a time period.</p>
        :type InputTotalToken: int
        :param _OutputTotalToken: <p>[tokens / apikey_usage family] Total output tokens within a time period.</p>
        :type OutputTotalToken: int
        :param _CacheTotalToken: <p>[tokens / apikey_usage family] Cumulative read cache tokens within a time period (cache hit part). Note: CacheTotalToken is a subset of InputTotalToken (included).</p>
        :type CacheTotalToken: int
        :param _SearchRequestCount: <p>Cumulative online search requests within a time period [search family]</p>
        :type SearchRequestCount: int
        :param _SearchCount: <p>Cumulative search engine call count within a time period</p>
        :type SearchCount: int
        :param _RequestCount: <p>Cumulative request count within a time period [apikey_usage family]</p>
        :type RequestCount: int
        :param _RequestFailCount: <p>Cumulative failed requests within a time period [apikey_usage family]</p>
        :type RequestFailCount: int
        """
        self._TotalToken = None
        self._InputTotalToken = None
        self._OutputTotalToken = None
        self._CacheTotalToken = None
        self._SearchRequestCount = None
        self._SearchCount = None
        self._RequestCount = None
        self._RequestFailCount = None

    @property
    def TotalToken(self):
        r"""<p>[tokens / apikey_usage family] Total tokens within a time period.</p>
        :rtype: int
        """
        return self._TotalToken

    @TotalToken.setter
    def TotalToken(self, TotalToken):
        self._TotalToken = TotalToken

    @property
    def InputTotalToken(self):
        r"""<p>[tokens / apikey_usage family] Total input tokens within a time period.</p>
        :rtype: int
        """
        return self._InputTotalToken

    @InputTotalToken.setter
    def InputTotalToken(self, InputTotalToken):
        self._InputTotalToken = InputTotalToken

    @property
    def OutputTotalToken(self):
        r"""<p>[tokens / apikey_usage family] Total output tokens within a time period.</p>
        :rtype: int
        """
        return self._OutputTotalToken

    @OutputTotalToken.setter
    def OutputTotalToken(self, OutputTotalToken):
        self._OutputTotalToken = OutputTotalToken

    @property
    def CacheTotalToken(self):
        r"""<p>[tokens / apikey_usage family] Cumulative read cache tokens within a time period (cache hit part). Note: CacheTotalToken is a subset of InputTotalToken (included).</p>
        :rtype: int
        """
        return self._CacheTotalToken

    @CacheTotalToken.setter
    def CacheTotalToken(self, CacheTotalToken):
        self._CacheTotalToken = CacheTotalToken

    @property
    def SearchRequestCount(self):
        r"""<p>Cumulative online search requests within a time period [search family]</p>
        :rtype: int
        """
        return self._SearchRequestCount

    @SearchRequestCount.setter
    def SearchRequestCount(self, SearchRequestCount):
        self._SearchRequestCount = SearchRequestCount

    @property
    def SearchCount(self):
        r"""<p>Cumulative search engine call count within a time period</p>
        :rtype: int
        """
        return self._SearchCount

    @SearchCount.setter
    def SearchCount(self, SearchCount):
        self._SearchCount = SearchCount

    @property
    def RequestCount(self):
        r"""<p>Cumulative request count within a time period [apikey_usage family]</p>
        :rtype: int
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount

    @property
    def RequestFailCount(self):
        r"""<p>Cumulative failed requests within a time period [apikey_usage family]</p>
        :rtype: int
        """
        return self._RequestFailCount

    @RequestFailCount.setter
    def RequestFailCount(self, RequestFailCount):
        self._RequestFailCount = RequestFailCount


    def _deserialize(self, params):
        self._TotalToken = params.get("TotalToken")
        self._InputTotalToken = params.get("InputTotalToken")
        self._OutputTotalToken = params.get("OutputTotalToken")
        self._CacheTotalToken = params.get("CacheTotalToken")
        self._SearchRequestCount = params.get("SearchRequestCount")
        self._SearchCount = params.get("SearchCount")
        self._RequestCount = params.get("RequestCount")
        self._RequestFailCount = params.get("RequestFailCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        