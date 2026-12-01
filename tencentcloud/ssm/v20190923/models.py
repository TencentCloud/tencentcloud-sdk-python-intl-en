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


class CreateProductSecretRequest(AbstractModel):
    r"""CreateProductSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name, which must be unique within the same region and can contain up to 128 bytes. It can contain only letters, digits, hyphens (-), and underscores (_), and must start with a letter or digit.</p>
        :type SecretName: str
        :param _UserNamePrefix: <p>Prefix of the user account name, specified by the user. It can contain up to 8 characters.<br>Valid characters:<br>Digits: [0, 9]<br>Lowercase letters: [a, z]<br>Uppercase letters: [A, Z]<br>Special characters (English symbols): Underscore (_)<br>The prefix must start with an uppercase or lowercase letter.</p>
        :type UserNamePrefix: str
        :param _ProductName: <p>Name of the cloud service bound to the credential, such as Mysql. You can call the DescribeSupportedProducts API to obtain the supported cloud service names.</p>
        :type ProductName: str
        :param _InstanceID: <p>Cloud service instance ID.</p>
        :type InstanceID: str
        :param _Domains: <p>Domain name of the account, in IP format. % is supported.</p>
        :type Domains: list of str
        :param _PrivilegesList: <p>List of permissions to grant when binding the credential to a cloud service instance.</p>
        :type PrivilegesList: list of ProductPrivilegeUnit
        :param _Description: <p>Description used to describe the purpose in detail, up to 2048 bytes.</p>
        :type Description: str
        :param _KmsKeyId: <p>Specifies the KMS CMK used to encrypt the credential.<br>If this parameter is empty, the CMK created by Secrets Manager by default is used for encryption.<br>You can also specify a KMS CMK created in the same region for encryption.</p>
        :type KmsKeyId: str
        :param _Tags: <p>Tag list.</p>
        :type Tags: list of Tag
        :param _RotationBeginTime: <p>User-defined rotation start time in the format of 2006-01-02 15:04:05.<br>This parameter is required when EnableRotation is True.</p>
        :type RotationBeginTime: str
        :param _EnableRotation: <p>Specifies whether to enable rotation.<br>True: Enable<br>False: Disable<br>If this parameter is not specified, False is used by default.</p>
        :type EnableRotation: bool
        :param _RotationFrequency: <p>Rotation period in days. Default value: 1.</p>
        :type RotationFrequency: int
        :param _KmsHsmClusterId: <p>ID of the dedicated KMS cluster. This parameter is valid when KmsKeyId is empty and a valid HsmClusterId exists in the user's KMS.</p>
        :type KmsHsmClusterId: str
        :param _AccountRemark: <p>Account remarks</p>
        :type AccountRemark: str
        :param _AccountType: <p>Database account type. This parameter is used only when creating SQL Server credentials. Only L3 is supported.</p><p>Valid values:</p><ul><li>L3: Account with regular permissions</li></ul>
        :type AccountType: str
        :param _EncryptType: <p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key</li><li>1: Software key</li></ul><p>Default value: 0</p>
        :type EncryptType: int
        """
        self._SecretName = None
        self._UserNamePrefix = None
        self._ProductName = None
        self._InstanceID = None
        self._Domains = None
        self._PrivilegesList = None
        self._Description = None
        self._KmsKeyId = None
        self._Tags = None
        self._RotationBeginTime = None
        self._EnableRotation = None
        self._RotationFrequency = None
        self._KmsHsmClusterId = None
        self._AccountRemark = None
        self._AccountType = None
        self._EncryptType = None

    @property
    def SecretName(self):
        r"""<p>Credential name, which must be unique within the same region and can contain up to 128 bytes. It can contain only letters, digits, hyphens (-), and underscores (_), and must start with a letter or digit.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def UserNamePrefix(self):
        r"""<p>Prefix of the user account name, specified by the user. It can contain up to 8 characters.<br>Valid characters:<br>Digits: [0, 9]<br>Lowercase letters: [a, z]<br>Uppercase letters: [A, Z]<br>Special characters (English symbols): Underscore (_)<br>The prefix must start with an uppercase or lowercase letter.</p>
        :rtype: str
        """
        return self._UserNamePrefix

    @UserNamePrefix.setter
    def UserNamePrefix(self, UserNamePrefix):
        self._UserNamePrefix = UserNamePrefix

    @property
    def ProductName(self):
        r"""<p>Name of the cloud service bound to the credential, such as Mysql. You can call the DescribeSupportedProducts API to obtain the supported cloud service names.</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def InstanceID(self):
        r"""<p>Cloud service instance ID.</p>
        :rtype: str
        """
        return self._InstanceID

    @InstanceID.setter
    def InstanceID(self, InstanceID):
        self._InstanceID = InstanceID

    @property
    def Domains(self):
        r"""<p>Domain name of the account, in IP format. % is supported.</p>
        :rtype: list of str
        """
        return self._Domains

    @Domains.setter
    def Domains(self, Domains):
        self._Domains = Domains

    @property
    def PrivilegesList(self):
        r"""<p>List of permissions to grant when binding the credential to a cloud service instance.</p>
        :rtype: list of ProductPrivilegeUnit
        """
        return self._PrivilegesList

    @PrivilegesList.setter
    def PrivilegesList(self, PrivilegesList):
        self._PrivilegesList = PrivilegesList

    @property
    def Description(self):
        r"""<p>Description used to describe the purpose in detail, up to 2048 bytes.</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>Specifies the KMS CMK used to encrypt the credential.<br>If this parameter is empty, the CMK created by Secrets Manager by default is used for encryption.<br>You can also specify a KMS CMK created in the same region for encryption.</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def Tags(self):
        r"""<p>Tag list.</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def RotationBeginTime(self):
        r"""<p>User-defined rotation start time in the format of 2006-01-02 15:04:05.<br>This parameter is required when EnableRotation is True.</p>
        :rtype: str
        """
        return self._RotationBeginTime

    @RotationBeginTime.setter
    def RotationBeginTime(self, RotationBeginTime):
        self._RotationBeginTime = RotationBeginTime

    @property
    def EnableRotation(self):
        r"""<p>Specifies whether to enable rotation.<br>True: Enable<br>False: Disable<br>If this parameter is not specified, False is used by default.</p>
        :rtype: bool
        """
        return self._EnableRotation

    @EnableRotation.setter
    def EnableRotation(self, EnableRotation):
        self._EnableRotation = EnableRotation

    @property
    def RotationFrequency(self):
        r"""<p>Rotation period in days. Default value: 1.</p>
        :rtype: int
        """
        return self._RotationFrequency

    @RotationFrequency.setter
    def RotationFrequency(self, RotationFrequency):
        self._RotationFrequency = RotationFrequency

    @property
    def KmsHsmClusterId(self):
        r"""<p>ID of the dedicated KMS cluster. This parameter is valid when KmsKeyId is empty and a valid HsmClusterId exists in the user's KMS.</p>
        :rtype: str
        """
        return self._KmsHsmClusterId

    @KmsHsmClusterId.setter
    def KmsHsmClusterId(self, KmsHsmClusterId):
        self._KmsHsmClusterId = KmsHsmClusterId

    @property
    def AccountRemark(self):
        r"""<p>Account remarks</p>
        :rtype: str
        """
        return self._AccountRemark

    @AccountRemark.setter
    def AccountRemark(self, AccountRemark):
        self._AccountRemark = AccountRemark

    @property
    def AccountType(self):
        r"""<p>Database account type. This parameter is used only when creating SQL Server credentials. Only L3 is supported.</p><p>Valid values:</p><ul><li>L3: Account with regular permissions</li></ul>
        :rtype: str
        """
        return self._AccountType

    @AccountType.setter
    def AccountType(self, AccountType):
        self._AccountType = AccountType

    @property
    def EncryptType(self):
        r"""<p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key</li><li>1: Software key</li></ul><p>Default value: 0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._UserNamePrefix = params.get("UserNamePrefix")
        self._ProductName = params.get("ProductName")
        self._InstanceID = params.get("InstanceID")
        self._Domains = params.get("Domains")
        if params.get("PrivilegesList") is not None:
            self._PrivilegesList = []
            for item in params.get("PrivilegesList"):
                obj = ProductPrivilegeUnit()
                obj._deserialize(item)
                self._PrivilegesList.append(obj)
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._RotationBeginTime = params.get("RotationBeginTime")
        self._EnableRotation = params.get("EnableRotation")
        self._RotationFrequency = params.get("RotationFrequency")
        self._KmsHsmClusterId = params.get("KmsHsmClusterId")
        self._AccountRemark = params.get("AccountRemark")
        self._AccountType = params.get("AccountType")
        self._EncryptType = params.get("EncryptType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProductSecretResponse(AbstractModel):
    r"""CreateProductSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Name of the created secret.</p>
        :type SecretName: str
        :param _TagCode: <p>Return code of the tag operation. 0: success; 1: internal error; 2: business processing error.</p>
        :type TagCode: int
        :param _TagMsg: <p>Return message of the tag operation.</p>
        :type TagMsg: str
        :param _FlowID: <p>ID of the asynchronous task for creating the cloud product secret.</p>
        :type FlowID: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._TagCode = None
        self._TagMsg = None
        self._FlowID = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Name of the created secret.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def TagCode(self):
        r"""<p>Return code of the tag operation. 0: success; 1: internal error; 2: business processing error.</p>
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""<p>Return message of the tag operation.</p>
        :rtype: str
        """
        return self._TagMsg

    @TagMsg.setter
    def TagMsg(self, TagMsg):
        self._TagMsg = TagMsg

    @property
    def FlowID(self):
        r"""<p>ID of the asynchronous task for creating the cloud product secret.</p>
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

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
        self._SecretName = params.get("SecretName")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._FlowID = params.get("FlowID")
        self._RequestId = params.get("RequestId")


class CreateSSHKeyPairSecretRequest(AbstractModel):
    r"""CreateSSHKeyPairSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name. It must be unique within the same region and can contain up to 128 bytes. It can contain only letters, digits, hyphens (-), and underscores (_), and must start with a letter or digit.</p>
        :type SecretName: str
        :param _ProjectId: <p>ID of the project to which the SSH key pair belongs after creation.</p>
        :type ProjectId: int
        :param _Description: <p>Description used to describe the purpose and other details. It can contain up to 2,048 bytes.</p>
        :type Description: str
        :param _KmsKeyId: <p>Specifies the KMS CMK used to encrypt the credential.<br>If this parameter is empty, the CMK created by Secrets Manager by default is used for encryption.<br>You can also specify a KMS CMK created in the same region for encryption.</p>
        :type KmsKeyId: str
        :param _Tags: <p>Tag list.</p>
        :type Tags: list of Tag
        :param _SSHKeyName: <p>User-defined name of the SSH key pair. It can contain digits, letters, and underscores (_), must start with a digit or letter, and can contain up to 25 characters.</p>
        :type SSHKeyName: str
        :param _KmsHsmClusterId: <p>ID of the dedicated KMS cluster. This parameter is valid only when KmsKeyId is empty and a valid HsmClusterId exists in KMS.</p>
        :type KmsHsmClusterId: str
        :param _EncryptType: <p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key</li><li>1: Software key</li></ul><p>Default value: 0</p>
        :type EncryptType: int
        """
        self._SecretName = None
        self._ProjectId = None
        self._Description = None
        self._KmsKeyId = None
        self._Tags = None
        self._SSHKeyName = None
        self._KmsHsmClusterId = None
        self._EncryptType = None

    @property
    def SecretName(self):
        r"""<p>Credential name. It must be unique within the same region and can contain up to 128 bytes. It can contain only letters, digits, hyphens (-), and underscores (_), and must start with a letter or digit.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def ProjectId(self):
        r"""<p>ID of the project to which the SSH key pair belongs after creation.</p>
        :rtype: int
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Description(self):
        r"""<p>Description used to describe the purpose and other details. It can contain up to 2,048 bytes.</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>Specifies the KMS CMK used to encrypt the credential.<br>If this parameter is empty, the CMK created by Secrets Manager by default is used for encryption.<br>You can also specify a KMS CMK created in the same region for encryption.</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def Tags(self):
        r"""<p>Tag list.</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def SSHKeyName(self):
        r"""<p>User-defined name of the SSH key pair. It can contain digits, letters, and underscores (_), must start with a digit or letter, and can contain up to 25 characters.</p>
        :rtype: str
        """
        return self._SSHKeyName

    @SSHKeyName.setter
    def SSHKeyName(self, SSHKeyName):
        self._SSHKeyName = SSHKeyName

    @property
    def KmsHsmClusterId(self):
        r"""<p>ID of the dedicated KMS cluster. This parameter is valid only when KmsKeyId is empty and a valid HsmClusterId exists in KMS.</p>
        :rtype: str
        """
        return self._KmsHsmClusterId

    @KmsHsmClusterId.setter
    def KmsHsmClusterId(self, KmsHsmClusterId):
        self._KmsHsmClusterId = KmsHsmClusterId

    @property
    def EncryptType(self):
        r"""<p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key</li><li>1: Software key</li></ul><p>Default value: 0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._ProjectId = params.get("ProjectId")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._SSHKeyName = params.get("SSHKeyName")
        self._KmsHsmClusterId = params.get("KmsHsmClusterId")
        self._EncryptType = params.get("EncryptType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSSHKeyPairSecretResponse(AbstractModel):
    r"""CreateSSHKeyPairSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Name of the created credential.</p>
        :type SecretName: str
        :param _SSHKeyID: <p>ID of the created SSH key.</p>
        :type SSHKeyID: str
        :param _SSHKeyName: <p>Name of the created SSH key.</p>
        :type SSHKeyName: str
        :param _TagCode: <p>Return code for tag operation. 0: Success; 1: Internal error; 2: Business processing error</p>
        :type TagCode: int
        :param _TagMsg: <p>Return message for tag operation.</p>
        :type TagMsg: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._SSHKeyID = None
        self._SSHKeyName = None
        self._TagCode = None
        self._TagMsg = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Name of the created credential.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def SSHKeyID(self):
        r"""<p>ID of the created SSH key.</p>
        :rtype: str
        """
        return self._SSHKeyID

    @SSHKeyID.setter
    def SSHKeyID(self, SSHKeyID):
        self._SSHKeyID = SSHKeyID

    @property
    def SSHKeyName(self):
        r"""<p>Name of the created SSH key.</p>
        :rtype: str
        """
        return self._SSHKeyName

    @SSHKeyName.setter
    def SSHKeyName(self, SSHKeyName):
        self._SSHKeyName = SSHKeyName

    @property
    def TagCode(self):
        r"""<p>Return code for tag operation. 0: Success; 1: Internal error; 2: Business processing error</p>
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""<p>Return message for tag operation.</p>
        :rtype: str
        """
        return self._TagMsg

    @TagMsg.setter
    def TagMsg(self, TagMsg):
        self._TagMsg = TagMsg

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
        self._SecretName = params.get("SecretName")
        self._SSHKeyID = params.get("SSHKeyID")
        self._SSHKeyName = params.get("SSHKeyName")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._RequestId = params.get("RequestId")


class CreateSecretRequest(AbstractModel):
    r"""CreateSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name, which must be unique within the same region and can contain up to 128 bytes. It can contain only letters, digits, hyphens (-), and underscores (_), and the first character must be a letter or digit. Once created, it cannot be modified.</p>
        :type SecretName: str
        :param _VersionId: <p>Credential version, which is used together with SecretName to query credential information. It can contain up to 64 bytes and can contain only letters, digits, hyphens (-), underscores (_), and periods (.), and must start with a letter or digit. If it is empty, the default initial credential version is used. This parameter is optional. If it is empty or the credential is a cloud product credential, the version defaults to SSM_Current.</p>
        :type VersionId: str
        :param _Description: <p>Description, which is used to describe the purpose in detail. It can contain up to 2048 bytes.</p>
        :type Description: str
        :param _KmsKeyId: <p>Specifies the KMS CMK used to encrypt the credential. If it is empty, the CMK created by Secrets Manager by default is used for encryption. You can also specify a KMS CMK created by yourself in the same region for encryption.</p>
        :type KmsKeyId: str
        :param _SecretType: <p>Credential type. The default value is 0, which indicates a custom credential.</p>
        :type SecretType: int
        :param _SecretBinary: <p>Plaintext of the binary credential after base64 encoding. You must set either SecretBinary or SecretString, but not both. The maximum size is 32 KB.</p>
        :type SecretBinary: str
        :param _SecretString: <p>Plaintext of the text credential, which does not need to be base64 encoded. You must set either SecretBinary or SecretString, but not both. The maximum size is 32 KB.</p>
        :type SecretString: str
        :param _AdditionalConfig: <p>JSON string used to specify additional configuration for a specific credential type.</p>
        :type AdditionalConfig: str
        :param _Tags: <p>Tag list.</p>
        :type Tags: list of Tag
        :param _KmsHsmClusterId: <p>ID of the dedicated KMS cluster. This parameter is valid only when KmsKeyId is empty and the user's KMS has a valid HsmClusterId.</p>
        :type KmsHsmClusterId: str
        :param _EncryptType: <p>Credential encryption type.</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Software key encryption</li></ul>
        :type EncryptType: int
        """
        self._SecretName = None
        self._VersionId = None
        self._Description = None
        self._KmsKeyId = None
        self._SecretType = None
        self._SecretBinary = None
        self._SecretString = None
        self._AdditionalConfig = None
        self._Tags = None
        self._KmsHsmClusterId = None
        self._EncryptType = None

    @property
    def SecretName(self):
        r"""<p>Credential name, which must be unique within the same region and can contain up to 128 bytes. It can contain only letters, digits, hyphens (-), and underscores (_), and the first character must be a letter or digit. Once created, it cannot be modified.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Credential version, which is used together with SecretName to query credential information. It can contain up to 64 bytes and can contain only letters, digits, hyphens (-), underscores (_), and periods (.), and must start with a letter or digit. If it is empty, the default initial credential version is used. This parameter is optional. If it is empty or the credential is a cloud product credential, the version defaults to SSM_Current.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Description(self):
        r"""<p>Description, which is used to describe the purpose in detail. It can contain up to 2048 bytes.</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>Specifies the KMS CMK used to encrypt the credential. If it is empty, the CMK created by Secrets Manager by default is used for encryption. You can also specify a KMS CMK created by yourself in the same region for encryption.</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def SecretType(self):
        r"""<p>Credential type. The default value is 0, which indicates a custom credential.</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def SecretBinary(self):
        r"""<p>Plaintext of the binary credential after base64 encoding. You must set either SecretBinary or SecretString, but not both. The maximum size is 32 KB.</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>Plaintext of the text credential, which does not need to be base64 encoded. You must set either SecretBinary or SecretString, but not both. The maximum size is 32 KB.</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

    @property
    def AdditionalConfig(self):
        r"""<p>JSON string used to specify additional configuration for a specific credential type.</p>
        :rtype: str
        """
        return self._AdditionalConfig

    @AdditionalConfig.setter
    def AdditionalConfig(self, AdditionalConfig):
        self._AdditionalConfig = AdditionalConfig

    @property
    def Tags(self):
        r"""<p>Tag list.</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def KmsHsmClusterId(self):
        r"""<p>ID of the dedicated KMS cluster. This parameter is valid only when KmsKeyId is empty and the user's KMS has a valid HsmClusterId.</p>
        :rtype: str
        """
        return self._KmsHsmClusterId

    @KmsHsmClusterId.setter
    def KmsHsmClusterId(self, KmsHsmClusterId):
        self._KmsHsmClusterId = KmsHsmClusterId

    @property
    def EncryptType(self):
        r"""<p>Credential encryption type.</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Software key encryption</li></ul>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        self._SecretType = params.get("SecretType")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._AdditionalConfig = params.get("AdditionalConfig")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._KmsHsmClusterId = params.get("KmsHsmClusterId")
        self._EncryptType = params.get("EncryptType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSecretResponse(AbstractModel):
    r"""CreateSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Name of the newly created credential.</p>
        :type SecretName: str
        :param _VersionId: <p>Newly created credential version.</p>
        :type VersionId: str
        :param _TagCode: <p>Return code of the tag operation. 0: success; 1: internal error; 2: business processing error</p>
        :type TagCode: int
        :param _TagMsg: <p>Return message of the tag operation</p>
        :type TagMsg: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._TagCode = None
        self._TagMsg = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Name of the newly created credential.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Newly created credential version.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def TagCode(self):
        r"""<p>Return code of the tag operation. 0: success; 1: internal error; 2: business processing error</p>
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""<p>Return message of the tag operation</p>
        :rtype: str
        """
        return self._TagMsg

    @TagMsg.setter
    def TagMsg(self, TagMsg):
        self._TagMsg = TagMsg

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._RequestId = params.get("RequestId")


class CreateServiceRequest(AbstractModel):
    r"""CreateService request structure.

    """

    def __init__(self):
        r"""
        :param _PayMode: <p>Only PostPay is supported. It is case-sensitive.</p><p>Valid values:</p><ul><li>PostPay: Postpaid pay-as-you-go billing mode</li></ul><p>Only PostPay is supported. It is case-sensitive.</p>
        :type PayMode: str
        :param _ClientToken: <p>Creation request identifier generated by the client. The same value must be used when retrying the same logical creation.</p><p>Parameter format: 1 to 64 visible ASCII characters (from ! to ~).</p><p>Input restrictions: required. It cannot contain spaces, Chinese characters, or control characters. It is recommended to use ssm-&lt;UUID&gt; and not to include keys or personal information.</p><p>Default value: Leave it empty. It is generated by the caller. Do not set a fixed default value.</p><p>SSM passes it through to the billing side and does not store or return it. If the order status is unknown, verify the order first before deciding whether to retry with the original value.</p>
        :type ClientToken: str
        """
        self._PayMode = None
        self._ClientToken = None

    @property
    def PayMode(self):
        r"""<p>Only PostPay is supported. It is case-sensitive.</p><p>Valid values:</p><ul><li>PostPay: Postpaid pay-as-you-go billing mode</li></ul><p>Only PostPay is supported. It is case-sensitive.</p>
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ClientToken(self):
        r"""<p>Creation request identifier generated by the client. The same value must be used when retrying the same logical creation.</p><p>Parameter format: 1 to 64 visible ASCII characters (from ! to ~).</p><p>Input restrictions: required. It cannot contain spaces, Chinese characters, or control characters. It is recommended to use ssm-&lt;UUID&gt; and not to include keys or personal information.</p><p>Default value: Leave it empty. It is generated by the caller. Do not set a fixed default value.</p><p>SSM passes it through to the billing side and does not store or return it. If the order status is unknown, verify the order first before deciding whether to retry with the original value.</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._PayMode = params.get("PayMode")
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateServiceResponse(AbstractModel):
    r"""CreateService response structure.

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>SSM service resource ID, which is saved by the caller to identify the service resource.</p><p>Parameter format: For postpaid services in phase 1, the ID is ssm_ plus AppId, for example, ssm_1250000000.</p><p>Default value: Leave it empty.</p><p>When returned, the resource may still be being provisioned, which does not mean that the service is available.</p>
        :type ResourceId: str
        :param _OrderId: <p>Billing transaction order number, which is used to verify the activation order.</p><p>Parameter format: Leave it empty. No fixed length or pure numeric format is guaranteed.</p><p>Default value: Leave it empty.</p><p>Order number returned by the billing system. The formation of an order does not mean that the provisioning is complete.</p>
        :type OrderId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ResourceId = None
        self._OrderId = None
        self._RequestId = None

    @property
    def ResourceId(self):
        r"""<p>SSM service resource ID, which is saved by the caller to identify the service resource.</p><p>Parameter format: For postpaid services in phase 1, the ID is ssm_ plus AppId, for example, ssm_1250000000.</p><p>Default value: Leave it empty.</p><p>When returned, the resource may still be being provisioned, which does not mean that the service is available.</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def OrderId(self):
        r"""<p>Billing transaction order number, which is used to verify the activation order.</p><p>Parameter format: Leave it empty. No fixed length or pure numeric format is guaranteed.</p><p>Default value: Leave it empty.</p><p>Order number returned by the billing system. The formation of an order does not mean that the provisioning is complete.</p>
        :rtype: str
        """
        return self._OrderId

    @OrderId.setter
    def OrderId(self, OrderId):
        self._OrderId = OrderId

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
        self._ResourceId = params.get("ResourceId")
        self._OrderId = params.get("OrderId")
        self._RequestId = params.get("RequestId")


class DeleteSecretRequest(AbstractModel):
    r"""DeleteSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the credential to delete.</p>
        :type SecretName: str
        :param _RecoveryWindowInDays: <p>Specifies the scheduled deletion date, in days. 0 (default) indicates immediate deletion, and 1-30 indicates the number of days to retain before permanent deletion.<br>When the credential type is SSH key pair credential, this field can only be set to 0.</p>
        :type RecoveryWindowInDays: int
        :param _CleanSSHKey: <p>This field is valid when the credential type is SSH key pair credential. Valid values:<br>True -- Cleans up not only the SSH key information stored in this credential, but also the SSH key pair on the CVM side. Note that if the SSH key is bound to a CVM instance at this time, the cleanup will fail.<br>False -- Cleans up only the SSH key information stored in this credential, and does not clean up on the CVM side.</p>
        :type CleanSSHKey: bool
        :param _DeleteMode: <p>Deletion mode</p><p>Valid values:</p><ul><li>0: Deletes only the credential.</li><li>1: Deletes both the credential and the account.</li></ul>
        :type DeleteMode: int
        """
        self._SecretName = None
        self._RecoveryWindowInDays = None
        self._CleanSSHKey = None
        self._DeleteMode = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the credential to delete.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def RecoveryWindowInDays(self):
        r"""<p>Specifies the scheduled deletion date, in days. 0 (default) indicates immediate deletion, and 1-30 indicates the number of days to retain before permanent deletion.<br>When the credential type is SSH key pair credential, this field can only be set to 0.</p>
        :rtype: int
        """
        return self._RecoveryWindowInDays

    @RecoveryWindowInDays.setter
    def RecoveryWindowInDays(self, RecoveryWindowInDays):
        self._RecoveryWindowInDays = RecoveryWindowInDays

    @property
    def CleanSSHKey(self):
        r"""<p>This field is valid when the credential type is SSH key pair credential. Valid values:<br>True -- Cleans up not only the SSH key information stored in this credential, but also the SSH key pair on the CVM side. Note that if the SSH key is bound to a CVM instance at this time, the cleanup will fail.<br>False -- Cleans up only the SSH key information stored in this credential, and does not clean up on the CVM side.</p>
        :rtype: bool
        """
        return self._CleanSSHKey

    @CleanSSHKey.setter
    def CleanSSHKey(self, CleanSSHKey):
        self._CleanSSHKey = CleanSSHKey

    @property
    def DeleteMode(self):
        r"""<p>Deletion mode</p><p>Valid values:</p><ul><li>0: Deletes only the credential.</li><li>1: Deletes both the credential and the account.</li></ul>
        :rtype: int
        """
        return self._DeleteMode

    @DeleteMode.setter
    def DeleteMode(self, DeleteMode):
        self._DeleteMode = DeleteMode


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._RecoveryWindowInDays = params.get("RecoveryWindowInDays")
        self._CleanSSHKey = params.get("CleanSSHKey")
        self._DeleteMode = params.get("DeleteMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSecretResponse(AbstractModel):
    r"""DeleteSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the secret to delete.</p>
        :type SecretName: str
        :param _DeleteTime: <p>Date when the secret is deleted, in unix timestamp.</p>
        :type DeleteTime: int
        :param _FlowID: <p>Asynchronous deletion task ID.</p>
        :type FlowID: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._DeleteTime = None
        self._FlowID = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the secret to delete.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def DeleteTime(self):
        r"""<p>Date when the secret is deleted, in unix timestamp.</p>
        :rtype: int
        """
        return self._DeleteTime

    @DeleteTime.setter
    def DeleteTime(self, DeleteTime):
        self._DeleteTime = DeleteTime

    @property
    def FlowID(self):
        r"""<p>Asynchronous deletion task ID.</p>
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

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
        self._SecretName = params.get("SecretName")
        self._DeleteTime = params.get("DeleteTime")
        self._FlowID = params.get("FlowID")
        self._RequestId = params.get("RequestId")


class DeleteSecretVersionRequest(AbstractModel):
    r"""DeleteSecretVersion request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the credential name.</p>
        :type SecretName: str
        :param _VersionId: <p>Specifies the version number of the credential to delete under this name.</p><p>Only custom credential versions can be deleted. If the target version holds the Stage_Current label, FailedOperation is returned. You must first migrate the label to another existing version through UpdateSecret. If there are concurrent writes or rotations and the shared write lock is not obtained, OperationDenied is returned.</p>
        :type VersionId: str
        """
        self._SecretName = None
        self._VersionId = None

    @property
    def SecretName(self):
        r"""<p>Specifies the credential name.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Specifies the version number of the credential to delete under this name.</p><p>Only custom credential versions can be deleted. If the target version holds the Stage_Current label, FailedOperation is returned. You must first migrate the label to another existing version through UpdateSecret. If there are concurrent writes or rotations and the shared write lock is not obtained, OperationDenied is returned.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSecretVersionResponse(AbstractModel):
    r"""DeleteSecretVersion response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Secret name.</p>
        :type SecretName: str
        :param _VersionId: <p>Secret version number.</p>
        :type VersionId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Secret name.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Secret version number.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._RequestId = params.get("RequestId")


class DescribeAsyncRequestInfoRequest(AbstractModel):
    r"""DescribeAsyncRequestInfo request structure.

    """

    def __init__(self):
        r"""
        :param _FlowID: Async task ID.
        :type FlowID: int
        """
        self._FlowID = None

    @property
    def FlowID(self):
        r"""Async task ID.
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID


    def _deserialize(self, params):
        self._FlowID = params.get("FlowID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAsyncRequestInfoResponse(AbstractModel):
    r"""DescribeAsyncRequestInfo response structure.

    """

    def __init__(self):
        r"""
        :param _TaskStatus: 0: Processing, 1: Succeeded, 2: Failed
        :type TaskStatus: int
        :param _Description: Task description.
        :type Description: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TaskStatus = None
        self._Description = None
        self._RequestId = None

    @property
    def TaskStatus(self):
        r"""0: Processing, 1: Succeeded, 2: Failed
        :rtype: int
        """
        return self._TaskStatus

    @TaskStatus.setter
    def TaskStatus(self, TaskStatus):
        self._TaskStatus = TaskStatus

    @property
    def Description(self):
        r"""Task description.
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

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
        self._TaskStatus = params.get("TaskStatus")
        self._Description = params.get("Description")
        self._RequestId = params.get("RequestId")


class DescribeRotationDetailRequest(AbstractModel):
    r"""DescribeRotationDetail request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Specifies the name of the credential whose rotation details are to be obtained.
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""Specifies the name of the credential whose rotation details are to be obtained.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRotationDetailResponse(AbstractModel):
    r"""DescribeRotationDetail response structure.

    """

    def __init__(self):
        r"""
        :param _EnableRotation: Indicates whether rotation is allowed. true indicates that rotation is enabled, and false indicates that rotation is disabled.
        :type EnableRotation: bool
        :param _Frequency: Rotation frequency, in days. Default value: 1 day.
        :type Frequency: int
        :param _LatestRotateTime: Time of the latest rotation, displayed as a time string in the format of 2006-01-02 15:04:05.
        :type LatestRotateTime: str
        :param _NextRotateBeginTime: Time when the next rotation starts, displayed as a time string in the format of 2006-01-02 15:04:05.
        :type NextRotateBeginTime: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._EnableRotation = None
        self._Frequency = None
        self._LatestRotateTime = None
        self._NextRotateBeginTime = None
        self._RequestId = None

    @property
    def EnableRotation(self):
        r"""Indicates whether rotation is allowed. true indicates that rotation is enabled, and false indicates that rotation is disabled.
        :rtype: bool
        """
        return self._EnableRotation

    @EnableRotation.setter
    def EnableRotation(self, EnableRotation):
        self._EnableRotation = EnableRotation

    @property
    def Frequency(self):
        r"""Rotation frequency, in days. Default value: 1 day.
        :rtype: int
        """
        return self._Frequency

    @Frequency.setter
    def Frequency(self, Frequency):
        self._Frequency = Frequency

    @property
    def LatestRotateTime(self):
        r"""Time of the latest rotation, displayed as a time string in the format of 2006-01-02 15:04:05.
        :rtype: str
        """
        return self._LatestRotateTime

    @LatestRotateTime.setter
    def LatestRotateTime(self, LatestRotateTime):
        self._LatestRotateTime = LatestRotateTime

    @property
    def NextRotateBeginTime(self):
        r"""Time when the next rotation starts, displayed as a time string in the format of 2006-01-02 15:04:05.
        :rtype: str
        """
        return self._NextRotateBeginTime

    @NextRotateBeginTime.setter
    def NextRotateBeginTime(self, NextRotateBeginTime):
        self._NextRotateBeginTime = NextRotateBeginTime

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
        self._EnableRotation = params.get("EnableRotation")
        self._Frequency = params.get("Frequency")
        self._LatestRotateTime = params.get("LatestRotateTime")
        self._NextRotateBeginTime = params.get("NextRotateBeginTime")
        self._RequestId = params.get("RequestId")


class DescribeRotationHistoryRequest(AbstractModel):
    r"""DescribeRotationHistory request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the credential whose rotation history is to be obtained.</p>
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the credential whose rotation history is to be obtained.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRotationHistoryResponse(AbstractModel):
    r"""DescribeRotationHistory response structure.

    """

    def __init__(self):
        r"""
        :param _VersionIDs: <p>List of version numbers</p>
        :type VersionIDs: list of str
        :param _TotalCount: <p>Number of version numbers. The maximum number of version numbers that can be displayed to users is 10.</p>
        :type TotalCount: int
        :param _AccountInfoList: <p>Information about the account associated with the secret</p>
        :type AccountInfoList: list of SecretAccountInfo
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._VersionIDs = None
        self._TotalCount = None
        self._AccountInfoList = None
        self._RequestId = None

    @property
    def VersionIDs(self):
        r"""<p>List of version numbers</p>
        :rtype: list of str
        """
        return self._VersionIDs

    @VersionIDs.setter
    def VersionIDs(self, VersionIDs):
        self._VersionIDs = VersionIDs

    @property
    def TotalCount(self):
        r"""<p>Number of version numbers. The maximum number of version numbers that can be displayed to users is 10.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def AccountInfoList(self):
        r"""<p>Information about the account associated with the secret</p>
        :rtype: list of SecretAccountInfo
        """
        return self._AccountInfoList

    @AccountInfoList.setter
    def AccountInfoList(self, AccountInfoList):
        self._AccountInfoList = AccountInfoList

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
        self._VersionIDs = params.get("VersionIDs")
        self._TotalCount = params.get("TotalCount")
        if params.get("AccountInfoList") is not None:
            self._AccountInfoList = []
            for item in params.get("AccountInfoList"):
                obj = SecretAccountInfo()
                obj._deserialize(item)
                self._AccountInfoList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSecretRequest(AbstractModel):
    r"""DescribeSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the credential whose details are to be obtained.</p>
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the credential whose details are to be obtained.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSecretResponse(AbstractModel):
    r"""DescribeSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name.</p>
        :type SecretName: str
        :param _Description: <p>Credential description.</p>
        :type Description: str
        :param _KmsKeyId: <p>KMS CMK ID used for encryption.</p>
        :type KmsKeyId: str
        :param _CreateUin: <p>Creator UIN.</p>
        :type CreateUin: int
        :param _Status: <p>Credential status: Enabled, Disabled, PendingDelete, Creating, Failed.</p>
        :type Status: str
        :param _DeleteTime: <p>Deletion date, Unix timestamp. The value is 0 for credentials not in the pending deletion status.</p>
        :type DeleteTime: int
        :param _CreateTime: <p>Creation date.</p>
        :type CreateTime: int
        :param _SecretType: <p>0 -- user-defined credential type; 1 -- database credential type; 2 -- SSH key pair credential type; 3 -- cloud API key (AKSK) credential type (to use this feature, contact cloud assistant to enable the allowlist separately); 4 -- Redis credential type.</p>
        :type SecretType: int
        :param _ProductName: <p>Cloud product name.</p>
        :type ProductName: str
        :param _ResourceID: <p>Cloud product instance ID.</p>
        :type ResourceID: str
        :param _RotationStatus: <p>Whether to enable rotation: True -- enable rotation; False -- disable rotation.</p>
        :type RotationStatus: bool
        :param _RotationFrequency: <p>Rotation period, in days by default.</p>
        :type RotationFrequency: int
        :param _ResourceName: <p>This field is valid when the credential type is SSH key pair credential, and it indicates the name of the SSH key pair credential.</p>
        :type ResourceName: str
        :param _ProjectID: <p>This field is valid when the credential type is SSH key pair credential, and it indicates the project ID to which the SSH key pair belongs.</p>
        :type ProjectID: int
        :param _AssociatedInstanceIDs: <p>This field is valid when the credential type is SSH key pair credential, and it indicates the ID of the CVM instance associated with the SSH key pair.</p>
        :type AssociatedInstanceIDs: list of str
        :param _TargetUin: <p>This field is valid when the credential type is cloud API key pair credential, and it indicates the UIN of the user to which the cloud API key pair belongs.</p>
        :type TargetUin: int
        :param _AdditionalConfig: <p>Additional credential configuration</p>
        :type AdditionalConfig: str
        :param _EncryptType: <p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Soft key encryption</li></ul><p>Default value: 0</p>
        :type EncryptType: int
        :param _EncryptSwitching: <p>Credential update status</p>
        :type EncryptSwitching: bool
        :param _CreateUinString: <p>Creator uin string</p>
        :type CreateUinString: str
        :param _TargetUinString: <p>UIN string of the user</p>
        :type TargetUinString: str
        :param _AccountInfoList: <p>Account information of the corresponding cloud product</p>
        :type AccountInfoList: list of SecretAccountInfo
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._Description = None
        self._KmsKeyId = None
        self._CreateUin = None
        self._Status = None
        self._DeleteTime = None
        self._CreateTime = None
        self._SecretType = None
        self._ProductName = None
        self._ResourceID = None
        self._RotationStatus = None
        self._RotationFrequency = None
        self._ResourceName = None
        self._ProjectID = None
        self._AssociatedInstanceIDs = None
        self._TargetUin = None
        self._AdditionalConfig = None
        self._EncryptType = None
        self._EncryptSwitching = None
        self._CreateUinString = None
        self._TargetUinString = None
        self._AccountInfoList = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Credential name.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Description(self):
        r"""<p>Credential description.</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>KMS CMK ID used for encryption.</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def CreateUin(self):
        r"""<p>Creator UIN.</p>
        :rtype: int
        """
        return self._CreateUin

    @CreateUin.setter
    def CreateUin(self, CreateUin):
        self._CreateUin = CreateUin

    @property
    def Status(self):
        r"""<p>Credential status: Enabled, Disabled, PendingDelete, Creating, Failed.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def DeleteTime(self):
        r"""<p>Deletion date, Unix timestamp. The value is 0 for credentials not in the pending deletion status.</p>
        :rtype: int
        """
        return self._DeleteTime

    @DeleteTime.setter
    def DeleteTime(self, DeleteTime):
        self._DeleteTime = DeleteTime

    @property
    def CreateTime(self):
        r"""<p>Creation date.</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def SecretType(self):
        r"""<p>0 -- user-defined credential type; 1 -- database credential type; 2 -- SSH key pair credential type; 3 -- cloud API key (AKSK) credential type (to use this feature, contact cloud assistant to enable the allowlist separately); 4 -- Redis credential type.</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def ProductName(self):
        r"""<p>Cloud product name.</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def ResourceID(self):
        r"""<p>Cloud product instance ID.</p>
        :rtype: str
        """
        return self._ResourceID

    @ResourceID.setter
    def ResourceID(self, ResourceID):
        self._ResourceID = ResourceID

    @property
    def RotationStatus(self):
        r"""<p>Whether to enable rotation: True -- enable rotation; False -- disable rotation.</p>
        :rtype: bool
        """
        return self._RotationStatus

    @RotationStatus.setter
    def RotationStatus(self, RotationStatus):
        self._RotationStatus = RotationStatus

    @property
    def RotationFrequency(self):
        r"""<p>Rotation period, in days by default.</p>
        :rtype: int
        """
        return self._RotationFrequency

    @RotationFrequency.setter
    def RotationFrequency(self, RotationFrequency):
        self._RotationFrequency = RotationFrequency

    @property
    def ResourceName(self):
        r"""<p>This field is valid when the credential type is SSH key pair credential, and it indicates the name of the SSH key pair credential.</p>
        :rtype: str
        """
        return self._ResourceName

    @ResourceName.setter
    def ResourceName(self, ResourceName):
        self._ResourceName = ResourceName

    @property
    def ProjectID(self):
        r"""<p>This field is valid when the credential type is SSH key pair credential, and it indicates the project ID to which the SSH key pair belongs.</p>
        :rtype: int
        """
        return self._ProjectID

    @ProjectID.setter
    def ProjectID(self, ProjectID):
        self._ProjectID = ProjectID

    @property
    def AssociatedInstanceIDs(self):
        r"""<p>This field is valid when the credential type is SSH key pair credential, and it indicates the ID of the CVM instance associated with the SSH key pair.</p>
        :rtype: list of str
        """
        return self._AssociatedInstanceIDs

    @AssociatedInstanceIDs.setter
    def AssociatedInstanceIDs(self, AssociatedInstanceIDs):
        self._AssociatedInstanceIDs = AssociatedInstanceIDs

    @property
    def TargetUin(self):
        r"""<p>This field is valid when the credential type is cloud API key pair credential, and it indicates the UIN of the user to which the cloud API key pair belongs.</p>
        :rtype: int
        """
        return self._TargetUin

    @TargetUin.setter
    def TargetUin(self, TargetUin):
        self._TargetUin = TargetUin

    @property
    def AdditionalConfig(self):
        r"""<p>Additional credential configuration</p>
        :rtype: str
        """
        return self._AdditionalConfig

    @AdditionalConfig.setter
    def AdditionalConfig(self, AdditionalConfig):
        self._AdditionalConfig = AdditionalConfig

    @property
    def EncryptType(self):
        r"""<p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Soft key encryption</li></ul><p>Default value: 0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def EncryptSwitching(self):
        r"""<p>Credential update status</p>
        :rtype: bool
        """
        return self._EncryptSwitching

    @EncryptSwitching.setter
    def EncryptSwitching(self, EncryptSwitching):
        self._EncryptSwitching = EncryptSwitching

    @property
    def CreateUinString(self):
        r"""<p>Creator uin string</p>
        :rtype: str
        """
        return self._CreateUinString

    @CreateUinString.setter
    def CreateUinString(self, CreateUinString):
        self._CreateUinString = CreateUinString

    @property
    def TargetUinString(self):
        r"""<p>UIN string of the user</p>
        :rtype: str
        """
        return self._TargetUinString

    @TargetUinString.setter
    def TargetUinString(self, TargetUinString):
        self._TargetUinString = TargetUinString

    @property
    def AccountInfoList(self):
        r"""<p>Account information of the corresponding cloud product</p>
        :rtype: list of SecretAccountInfo
        """
        return self._AccountInfoList

    @AccountInfoList.setter
    def AccountInfoList(self, AccountInfoList):
        self._AccountInfoList = AccountInfoList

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
        self._SecretName = params.get("SecretName")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        self._CreateUin = params.get("CreateUin")
        self._Status = params.get("Status")
        self._DeleteTime = params.get("DeleteTime")
        self._CreateTime = params.get("CreateTime")
        self._SecretType = params.get("SecretType")
        self._ProductName = params.get("ProductName")
        self._ResourceID = params.get("ResourceID")
        self._RotationStatus = params.get("RotationStatus")
        self._RotationFrequency = params.get("RotationFrequency")
        self._ResourceName = params.get("ResourceName")
        self._ProjectID = params.get("ProjectID")
        self._AssociatedInstanceIDs = params.get("AssociatedInstanceIDs")
        self._TargetUin = params.get("TargetUin")
        self._AdditionalConfig = params.get("AdditionalConfig")
        self._EncryptType = params.get("EncryptType")
        self._EncryptSwitching = params.get("EncryptSwitching")
        self._CreateUinString = params.get("CreateUinString")
        self._TargetUinString = params.get("TargetUinString")
        if params.get("AccountInfoList") is not None:
            self._AccountInfoList = []
            for item in params.get("AccountInfoList"):
                obj = SecretAccountInfo()
                obj._deserialize(item)
                self._AccountInfoList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSupportedProductsRequest(AbstractModel):
    r"""DescribeSupportedProducts request structure.

    """


class DescribeSupportedProductsResponse(AbstractModel):
    r"""DescribeSupportedProducts response structure.

    """

    def __init__(self):
        r"""
        :param _Products: List of all supported cloud products.
The mapping between each cloud product and credential type is as follows:
When SecretType is 1, the supported cloud products include: Mysql, Tdsql-mysql, and Tdsql_C_Mysql;
When SecretType is 2, the supported product list is: Cvm;
When SecretType is 3, the supported product list is: Cam (to use this feature, contact Cloud Assistant to enable the allowlist separately);
When SecretType is 4, the supported product list is: Redis.
        :type Products: list of str
        :param _TotalCount: Number of supported products
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Products = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Products(self):
        r"""List of all supported cloud products.
The mapping between each cloud product and credential type is as follows:
When SecretType is 1, the supported cloud products include: Mysql, Tdsql-mysql, and Tdsql_C_Mysql;
When SecretType is 2, the supported product list is: Cvm;
When SecretType is 3, the supported product list is: Cam (to use this feature, contact Cloud Assistant to enable the allowlist separately);
When SecretType is 4, the supported product list is: Redis.
        :rtype: list of str
        """
        return self._Products

    @Products.setter
    def Products(self, Products):
        self._Products = Products

    @property
    def TotalCount(self):
        r"""Number of supported products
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
        self._Products = params.get("Products")
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DisableSecretRequest(AbstractModel):
    r"""DisableSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Specifies the name of the secret to disable.
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""Specifies the name of the secret to disable.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableSecretResponse(AbstractModel):
    r"""DisableSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Name of the disabled credential.
        :type SecretName: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""Name of the disabled credential.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class EnableSecretRequest(AbstractModel):
    r"""EnableSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Specifies the name of the secret to enable.
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""Specifies the name of the secret to enable.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableSecretResponse(AbstractModel):
    r"""EnableSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Name of the enabled credential.
        :type SecretName: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""Name of the enabled credential.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class GetRegionsRequest(AbstractModel):
    r"""GetRegions request structure.

    """


class GetRegionsResponse(AbstractModel):
    r"""GetRegions response structure.

    """

    def __init__(self):
        r"""
        :param _Regions: List of regions.
        :type Regions: list of str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Regions = None
        self._RequestId = None

    @property
    def Regions(self):
        r"""List of regions.
        :rtype: list of str
        """
        return self._Regions

    @Regions.setter
    def Regions(self, Regions):
        self._Regions = Regions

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
        self._Regions = params.get("Regions")
        self._RequestId = params.get("RequestId")


class GetSSHKeyPairValueRequest(AbstractModel):
    r"""GetSSHKeyPairValue request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Secret name. This secret can only be of the SSH key pair secret type.
        :type SecretName: str
        :param _SSHKeyId: SSH key pair ID, which is the unique identifier of the SSH key pair in CVM.
        :type SSHKeyId: str
        """
        self._SecretName = None
        self._SSHKeyId = None

    @property
    def SecretName(self):
        r"""Secret name. This secret can only be of the SSH key pair secret type.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def SSHKeyId(self):
        r"""SSH key pair ID, which is the unique identifier of the SSH key pair in CVM.
        :rtype: str
        """
        return self._SSHKeyId

    @SSHKeyId.setter
    def SSHKeyId(self, SSHKeyId):
        self._SSHKeyId = SSHKeyId


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._SSHKeyId = params.get("SSHKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSSHKeyPairValueResponse(AbstractModel):
    r"""GetSSHKeyPairValue response structure.

    """

    def __init__(self):
        r"""
        :param _SSHKeyID: SSH key pair ID.
        :type SSHKeyID: str
        :param _PublicKey: Public key in plaintext, encoded in base64.
        :type PublicKey: str
        :param _PrivateKey: Private key in plaintext, encoded in base64.
        :type PrivateKey: str
        :param _ProjectID: ID of the project to which the key pair belongs.
        :type ProjectID: int
        :param _SSHKeyDescription: Description of the SSH key pair.
Users can modify the description of the key pair in the CVM console.
        :type SSHKeyDescription: str
        :param _SSHKeyName: Name of the SSH key pair.
Users can modify the name of the key pair in the CVM console.
        :type SSHKeyName: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SSHKeyID = None
        self._PublicKey = None
        self._PrivateKey = None
        self._ProjectID = None
        self._SSHKeyDescription = None
        self._SSHKeyName = None
        self._RequestId = None

    @property
    def SSHKeyID(self):
        r"""SSH key pair ID.
        :rtype: str
        """
        return self._SSHKeyID

    @SSHKeyID.setter
    def SSHKeyID(self, SSHKeyID):
        self._SSHKeyID = SSHKeyID

    @property
    def PublicKey(self):
        r"""Public key in plaintext, encoded in base64.
        :rtype: str
        """
        return self._PublicKey

    @PublicKey.setter
    def PublicKey(self, PublicKey):
        self._PublicKey = PublicKey

    @property
    def PrivateKey(self):
        r"""Private key in plaintext, encoded in base64.
        :rtype: str
        """
        return self._PrivateKey

    @PrivateKey.setter
    def PrivateKey(self, PrivateKey):
        self._PrivateKey = PrivateKey

    @property
    def ProjectID(self):
        r"""ID of the project to which the key pair belongs.
        :rtype: int
        """
        return self._ProjectID

    @ProjectID.setter
    def ProjectID(self, ProjectID):
        self._ProjectID = ProjectID

    @property
    def SSHKeyDescription(self):
        r"""Description of the SSH key pair.
Users can modify the description of the key pair in the CVM console.
        :rtype: str
        """
        return self._SSHKeyDescription

    @SSHKeyDescription.setter
    def SSHKeyDescription(self, SSHKeyDescription):
        self._SSHKeyDescription = SSHKeyDescription

    @property
    def SSHKeyName(self):
        r"""Name of the SSH key pair.
Users can modify the name of the key pair in the CVM console.
        :rtype: str
        """
        return self._SSHKeyName

    @SSHKeyName.setter
    def SSHKeyName(self, SSHKeyName):
        self._SSHKeyName = SSHKeyName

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
        self._SSHKeyID = params.get("SSHKeyID")
        self._PublicKey = params.get("PublicKey")
        self._PrivateKey = params.get("PrivateKey")
        self._ProjectID = params.get("ProjectID")
        self._SSHKeyDescription = params.get("SSHKeyDescription")
        self._SSHKeyName = params.get("SSHKeyName")
        self._RequestId = params.get("RequestId")


class GetSecretValueRequest(AbstractModel):
    r"""GetSecretValue request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the credential.</p>
        :type SecretName: str
        :param _VersionId: <p>Specifies the version ID of the credential to read. If only VersionId is passed, the specified version is read. For cloud product credentials and Redis/MongoDB credentials, the current version can be read through SSM_Current.</p><p>Input limits: If VersionStage is also specified, both must point to the same version; Otherwise, ResourceNotFound is returned.</p><p>For custom, cloud product, and Redis/MongoDB credentials, if neither VersionId nor VersionStage is specified, the version pointed to by the Stage_Current tag is read by default. If this tag is not set, InvalidParameterValue is returned, and it does not fall back to SSM_Current.</p>
        :type VersionId: str
        :param _EncryptionPublicKey: <p>PEM-format public key used to encrypt the returned credential value. RSA 2048 and SM2 are supported. If not specified, the credential value is returned in the original way.</p>
        :type EncryptionPublicKey: str
        :param _EncryptionAlgorithm: <p>Asymmetric encryption algorithm. It takes effect only when EncryptionPublicKey is specified. Supported algorithms: SM2, SM2_C1C3C2_ASN1, RSAES_PKCS1_V1_5, RSAES_OAEP_SHA_1, and RSAES_OAEP_SHA_256. The default value is SM2.</p>
        :type EncryptionAlgorithm: str
        :param _VersionStage: <p>Tag used to select the credential version. It supports custom, cloud product, and Redis/MongoDB credentials.</p><p>Valid values:</p><ul><li>Stage_Current: Reads the version bound to the current version tag set by the user. The tag is not set automatically and does not migrate with the account.</li></ul><p>Only Stage_Current is supported, and it is case-sensitive. If only the tag is passed, the value is obtained based on the binding relationship. If it is passed together with VersionId, both must point to the same version. If neither is passed, Stage_Current is resolved by default. If this tag is not set, InvalidParameterValue is returned.</p>
        :type VersionStage: str
        """
        self._SecretName = None
        self._VersionId = None
        self._EncryptionPublicKey = None
        self._EncryptionAlgorithm = None
        self._VersionStage = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the credential.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Specifies the version ID of the credential to read. If only VersionId is passed, the specified version is read. For cloud product credentials and Redis/MongoDB credentials, the current version can be read through SSM_Current.</p><p>Input limits: If VersionStage is also specified, both must point to the same version; Otherwise, ResourceNotFound is returned.</p><p>For custom, cloud product, and Redis/MongoDB credentials, if neither VersionId nor VersionStage is specified, the version pointed to by the Stage_Current tag is read by default. If this tag is not set, InvalidParameterValue is returned, and it does not fall back to SSM_Current.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def EncryptionPublicKey(self):
        r"""<p>PEM-format public key used to encrypt the returned credential value. RSA 2048 and SM2 are supported. If not specified, the credential value is returned in the original way.</p>
        :rtype: str
        """
        return self._EncryptionPublicKey

    @EncryptionPublicKey.setter
    def EncryptionPublicKey(self, EncryptionPublicKey):
        self._EncryptionPublicKey = EncryptionPublicKey

    @property
    def EncryptionAlgorithm(self):
        r"""<p>Asymmetric encryption algorithm. It takes effect only when EncryptionPublicKey is specified. Supported algorithms: SM2, SM2_C1C3C2_ASN1, RSAES_PKCS1_V1_5, RSAES_OAEP_SHA_1, and RSAES_OAEP_SHA_256. The default value is SM2.</p>
        :rtype: str
        """
        return self._EncryptionAlgorithm

    @EncryptionAlgorithm.setter
    def EncryptionAlgorithm(self, EncryptionAlgorithm):
        self._EncryptionAlgorithm = EncryptionAlgorithm

    @property
    def VersionStage(self):
        r"""<p>Tag used to select the credential version. It supports custom, cloud product, and Redis/MongoDB credentials.</p><p>Valid values:</p><ul><li>Stage_Current: Reads the version bound to the current version tag set by the user. The tag is not set automatically and does not migrate with the account.</li></ul><p>Only Stage_Current is supported, and it is case-sensitive. If only the tag is passed, the value is obtained based on the binding relationship. If it is passed together with VersionId, both must point to the same version. If neither is passed, Stage_Current is resolved by default. If this tag is not set, InvalidParameterValue is returned.</p>
        :rtype: str
        """
        return self._VersionStage

    @VersionStage.setter
    def VersionStage(self, VersionStage):
        self._VersionStage = VersionStage


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._EncryptionPublicKey = params.get("EncryptionPublicKey")
        self._EncryptionAlgorithm = params.get("EncryptionAlgorithm")
        self._VersionStage = params.get("VersionStage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSecretValueResponse(AbstractModel):
    r"""GetSecretValue response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name.</p>
        :type SecretName: str
        :param _VersionId: <p>Version number of the credential.</p>
        :type VersionId: str
        :param _SecretBinary: <p>If binary data is specified when creating a credential (CreateSecret), this field is returned and encoded in base64. The application needs to decode the base64 data to obtain the original data.<br>Only one of SecretBinary and SecretString is not empty.</p>
        :type SecretBinary: str
        :param _SecretString: <p>If plaintext data is specified when creating a credential (CreateSecret), this field is returned.<br>Only one of SecretBinary and SecretString is not empty.</p>
        :type SecretString: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._SecretBinary = None
        self._SecretString = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Credential name.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Version number of the credential.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def SecretBinary(self):
        r"""<p>If binary data is specified when creating a credential (CreateSecret), this field is returned and encoded in base64. The application needs to decode the base64 data to obtain the original data.<br>Only one of SecretBinary and SecretString is not empty.</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>If plaintext data is specified when creating a credential (CreateSecret), this field is returned.<br>Only one of SecretBinary and SecretString is not empty.</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._RequestId = params.get("RequestId")


class GetServiceStatusRequest(AbstractModel):
    r"""GetServiceStatus request structure.

    """


class GetServiceStatusResponse(AbstractModel):
    r"""GetServiceStatus response structure.

    """

    def __init__(self):
        r"""
        :param _ServiceEnabled: <p>true indicates that the service is activated, and false indicates that the service is not activated.</p>
        :type ServiceEnabled: bool
        :param _InvalidType: <p>Service unavailability type. Valid values: 0 - not purchased; 1 - normal; 2 - service suspended due to overdue payment; 3 - resource released.</p>
        :type InvalidType: int
        :param _AccessKeyEscrowEnabled: <p>true indicates that the user can use the key escrow feature, and <br>false indicates that the user cannot use the key escrow feature for the time being.</p>
        :type AccessKeyEscrowEnabled: bool
        :param _ExpireTime: <p>Expiration time.</p>
        :type ExpireTime: str
        :param _QPSLimit: <p>Computing performance limit.</p>
        :type QPSLimit: int
        :param _SecretLimit: <p>Credential quantity limit.</p>
        :type SecretLimit: int
        :param _PayModel: <p>Billing mode.</p>
        :type PayModel: str
        :param _RenewFlag: <p>Auto-renewal flag. Valid values: 0 - Manual renewal; 1 - Auto-renewal; 2 - No renewal upon expiration.</p>
        :type RenewFlag: int
        :param _ResourceId: <p>Resource ID.</p>
        :type ResourceId: str
        :param _TotalCount: <p>Number of managed credentials.</p>
        :type TotalCount: int
        :param _ResourceRegion: <p>Region ID of the prepaid SSM resource.</p>
        :type ResourceRegion: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ServiceEnabled = None
        self._InvalidType = None
        self._AccessKeyEscrowEnabled = None
        self._ExpireTime = None
        self._QPSLimit = None
        self._SecretLimit = None
        self._PayModel = None
        self._RenewFlag = None
        self._ResourceId = None
        self._TotalCount = None
        self._ResourceRegion = None
        self._RequestId = None

    @property
    def ServiceEnabled(self):
        r"""<p>true indicates that the service is activated, and false indicates that the service is not activated.</p>
        :rtype: bool
        """
        return self._ServiceEnabled

    @ServiceEnabled.setter
    def ServiceEnabled(self, ServiceEnabled):
        self._ServiceEnabled = ServiceEnabled

    @property
    def InvalidType(self):
        r"""<p>Service unavailability type. Valid values: 0 - not purchased; 1 - normal; 2 - service suspended due to overdue payment; 3 - resource released.</p>
        :rtype: int
        """
        return self._InvalidType

    @InvalidType.setter
    def InvalidType(self, InvalidType):
        self._InvalidType = InvalidType

    @property
    def AccessKeyEscrowEnabled(self):
        r"""<p>true indicates that the user can use the key escrow feature, and <br>false indicates that the user cannot use the key escrow feature for the time being.</p>
        :rtype: bool
        """
        return self._AccessKeyEscrowEnabled

    @AccessKeyEscrowEnabled.setter
    def AccessKeyEscrowEnabled(self, AccessKeyEscrowEnabled):
        self._AccessKeyEscrowEnabled = AccessKeyEscrowEnabled

    @property
    def ExpireTime(self):
        r"""<p>Expiration time.</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def QPSLimit(self):
        r"""<p>Computing performance limit.</p>
        :rtype: int
        """
        return self._QPSLimit

    @QPSLimit.setter
    def QPSLimit(self, QPSLimit):
        self._QPSLimit = QPSLimit

    @property
    def SecretLimit(self):
        r"""<p>Credential quantity limit.</p>
        :rtype: int
        """
        return self._SecretLimit

    @SecretLimit.setter
    def SecretLimit(self, SecretLimit):
        self._SecretLimit = SecretLimit

    @property
    def PayModel(self):
        r"""<p>Billing mode.</p>
        :rtype: str
        """
        return self._PayModel

    @PayModel.setter
    def PayModel(self, PayModel):
        self._PayModel = PayModel

    @property
    def RenewFlag(self):
        r"""<p>Auto-renewal flag. Valid values: 0 - Manual renewal; 1 - Auto-renewal; 2 - No renewal upon expiration.</p>
        :rtype: int
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def ResourceId(self):
        r"""<p>Resource ID.</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def TotalCount(self):
        r"""<p>Number of managed credentials.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ResourceRegion(self):
        r"""<p>Region ID of the prepaid SSM resource.</p>
        :rtype: int
        """
        return self._ResourceRegion

    @ResourceRegion.setter
    def ResourceRegion(self, ResourceRegion):
        self._ResourceRegion = ResourceRegion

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
        self._ServiceEnabled = params.get("ServiceEnabled")
        self._InvalidType = params.get("InvalidType")
        self._AccessKeyEscrowEnabled = params.get("AccessKeyEscrowEnabled")
        self._ExpireTime = params.get("ExpireTime")
        self._QPSLimit = params.get("QPSLimit")
        self._SecretLimit = params.get("SecretLimit")
        self._PayModel = params.get("PayModel")
        self._RenewFlag = params.get("RenewFlag")
        self._ResourceId = params.get("ResourceId")
        self._TotalCount = params.get("TotalCount")
        self._ResourceRegion = params.get("ResourceRegion")
        self._RequestId = params.get("RequestId")


class ListSecretVersionIdsRequest(AbstractModel):
    r"""ListSecretVersionIds request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Credential name
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""Credential name
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListSecretVersionIdsResponse(AbstractModel):
    r"""ListSecretVersionIds response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Credential name.
        :type SecretName: str
        :param _Versions: List of VersionIds.
        :type Versions: list of VersionInfo
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._Versions = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""Credential name.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Versions(self):
        r"""List of VersionIds.
        :rtype: list of VersionInfo
        """
        return self._Versions

    @Versions.setter
    def Versions(self, Versions):
        self._Versions = Versions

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
        self._SecretName = params.get("SecretName")
        if params.get("Versions") is not None:
            self._Versions = []
            for item in params.get("Versions"):
                obj = VersionInfo()
                obj._deserialize(item)
                self._Versions.append(obj)
        self._RequestId = params.get("RequestId")


class ListSecretsRequest(AbstractModel):
    r"""ListSecrets request structure.

    """

    def __init__(self):
        r"""
        :param _Offset: <p>Start position of the query list, starting from 0. The default value is 0 if not set.</p>
        :type Offset: int
        :param _Limit: <p>Maximum number of results returned for a single query. The default value is 20 if it is set to 0 or not set.</p>
        :type Limit: int
        :param _OrderType: <p>Sorting method by creation time. The default value is 0, which indicates descending order. 1 indicates ascending order.</p>
        :type OrderType: int
        :param _State: <p>Filters by credential status.<br>The default value is 0, which indicates querying all.<br>1 -- Indicates querying the list of Enabled credentials.<br>2 -- Indicates querying the list of Disabled credentials.<br>3 -- Indicates querying the list of PendingDelete credentials.<br>4 -- Indicates PendingCreate.<br>5 -- Indicates CreateFailed.<br>The PendingCreate and CreateFailed statuses only take effect when SecretType is a cloud product credential.</p>
        :type State: int
        :param _SearchSecretName: <p>Filters by credential name. An empty value indicates no filtering.</p>
        :type SearchSecretName: str
        :param _TagFilters: <p>Tag filter condition.</p>
        :type TagFilters: list of TagFilter
        :param _SecretType: <p>0 -- Indicates a user-defined credential. The default value is 0.<br>1 -- Indicates a user cloud product credential.<br>2 -- Indicates an SSH key pair credential.<br>3 -- Indicates a cloud API key pair credential.</p>
        :type SecretType: int
        :param _ProductName: <p>This parameter only takes effect when the SecretType parameter value is 1.<br>When the SecretType value is 1:<br>If the ProductName value is empty, it indicates querying all types of cloud product credentials.<br>If the ProductName value is a specified cloud product value such as Mysql, it indicates querying Mysql database credentials.<br>If the ProductName value contains multiple cloud product values, such as Mysql,Tdsql-mysql,Tdsql_C_Mysql (multiple values separated by commas), it indicates querying credentials of three cloud product types.<br>For the supported cloud product list, call the DescribeSupportedProducts API.</p>
        :type ProductName: str
        :param _EncryptType: <p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Soft key encryption</li></ul><p>Default value: 0</p>
        :type EncryptType: int
        :param _InstanceID: <p>Cloud product instance ID</p>
        :type InstanceID: str
        """
        self._Offset = None
        self._Limit = None
        self._OrderType = None
        self._State = None
        self._SearchSecretName = None
        self._TagFilters = None
        self._SecretType = None
        self._ProductName = None
        self._EncryptType = None
        self._InstanceID = None

    @property
    def Offset(self):
        r"""<p>Start position of the query list, starting from 0. The default value is 0 if not set.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Maximum number of results returned for a single query. The default value is 20 if it is set to 0 or not set.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderType(self):
        r"""<p>Sorting method by creation time. The default value is 0, which indicates descending order. 1 indicates ascending order.</p>
        :rtype: int
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def State(self):
        r"""<p>Filters by credential status.<br>The default value is 0, which indicates querying all.<br>1 -- Indicates querying the list of Enabled credentials.<br>2 -- Indicates querying the list of Disabled credentials.<br>3 -- Indicates querying the list of PendingDelete credentials.<br>4 -- Indicates PendingCreate.<br>5 -- Indicates CreateFailed.<br>The PendingCreate and CreateFailed statuses only take effect when SecretType is a cloud product credential.</p>
        :rtype: int
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def SearchSecretName(self):
        r"""<p>Filters by credential name. An empty value indicates no filtering.</p>
        :rtype: str
        """
        return self._SearchSecretName

    @SearchSecretName.setter
    def SearchSecretName(self, SearchSecretName):
        self._SearchSecretName = SearchSecretName

    @property
    def TagFilters(self):
        r"""<p>Tag filter condition.</p>
        :rtype: list of TagFilter
        """
        return self._TagFilters

    @TagFilters.setter
    def TagFilters(self, TagFilters):
        self._TagFilters = TagFilters

    @property
    def SecretType(self):
        r"""<p>0 -- Indicates a user-defined credential. The default value is 0.<br>1 -- Indicates a user cloud product credential.<br>2 -- Indicates an SSH key pair credential.<br>3 -- Indicates a cloud API key pair credential.</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def ProductName(self):
        r"""<p>This parameter only takes effect when the SecretType parameter value is 1.<br>When the SecretType value is 1:<br>If the ProductName value is empty, it indicates querying all types of cloud product credentials.<br>If the ProductName value is a specified cloud product value such as Mysql, it indicates querying Mysql database credentials.<br>If the ProductName value contains multiple cloud product values, such as Mysql,Tdsql-mysql,Tdsql_C_Mysql (multiple values separated by commas), it indicates querying credentials of three cloud product types.<br>For the supported cloud product list, call the DescribeSupportedProducts API.</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def EncryptType(self):
        r"""<p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Soft key encryption</li></ul><p>Default value: 0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def InstanceID(self):
        r"""<p>Cloud product instance ID</p>
        :rtype: str
        """
        return self._InstanceID

    @InstanceID.setter
    def InstanceID(self, InstanceID):
        self._InstanceID = InstanceID


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderType = params.get("OrderType")
        self._State = params.get("State")
        self._SearchSecretName = params.get("SearchSecretName")
        if params.get("TagFilters") is not None:
            self._TagFilters = []
            for item in params.get("TagFilters"):
                obj = TagFilter()
                obj._deserialize(item)
                self._TagFilters.append(obj)
        self._SecretType = params.get("SecretType")
        self._ProductName = params.get("ProductName")
        self._EncryptType = params.get("EncryptType")
        self._InstanceID = params.get("InstanceID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListSecretsResponse(AbstractModel):
    r"""ListSecrets response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of credentials filtered by State and SearchSecretName.</p>
        :type TotalCount: int
        :param _SecretMetadatas: <p>Returns the list of credential information.</p>
        :type SecretMetadatas: list of SecretMetadata
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._SecretMetadatas = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total number of credentials filtered by State and SearchSecretName.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SecretMetadatas(self):
        r"""<p>Returns the list of credential information.</p>
        :rtype: list of SecretMetadata
        """
        return self._SecretMetadatas

    @SecretMetadatas.setter
    def SecretMetadatas(self, SecretMetadatas):
        self._SecretMetadatas = SecretMetadatas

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
        self._TotalCount = params.get("TotalCount")
        if params.get("SecretMetadatas") is not None:
            self._SecretMetadatas = []
            for item in params.get("SecretMetadatas"):
                obj = SecretMetadata()
                obj._deserialize(item)
                self._SecretMetadatas.append(obj)
        self._RequestId = params.get("RequestId")


class ProductPrivilegeUnit(AbstractModel):
    r"""Permissions granted to the credential when it is associated with a product.

    """

    def __init__(self):
        r"""
        :param _PrivilegeName: Permission name. Currently supported options:
GlobalPrivileges
DatabasePrivileges
TablePrivileges
ColumnPrivileges

When the permission is DatabasePrivileges, the database name must be specified through the Database parameter;

When the permission is TablePrivileges, the database name and the table name in the database must be specified through the Database and TableName parameters;

When the permission is ColumnPrivileges, the database, the table name in the database, and the column name in the table must be specified through the Database, TableName, and CoulmnName parameters.
        :type PrivilegeName: str
        :param _Privileges: List of permissions.
For Mysql, the optional permission values are:

1. For GlobalPrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","DELETE","CREATE", "PROCESS", "DROP","REFERENCES","INDEX","ALTER","SHOW DATABASES","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER".
Note: If this parameter is not passed, the permission will be cleared.

2. For DatabasePrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER".
Note: If this parameter is not passed, the permission will be cleared.

3. For TablePrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE VIEW","SHOW VIEW", "TRIGGER".
Note: If this parameter is not passed, the permission will be cleared.

4. For ColumnPrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","REFERENCES".
Note: If this parameter is not passed, the permission will be cleared.
        :type Privileges: list of str
        :param _Database: This value is valid only when PrivilegeName is DatabasePrivileges.
        :type Database: str
        :param _TableName: This value is valid only when PrivilegeName is TablePrivileges, and in this case, Database must be filled in to explicitly specify the database instance.
        :type TableName: str
        :param _ColumnName: This value is valid only when PrivilegeName is ColumnPrivileges, and in this case, the following must be filled in:
Database - explicitly specifies the database instance.
TableName - explicitly specifies the table.
        :type ColumnName: str
        :param _SchemaName: This value is valid only when PrivilegeName is SchemaPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type SchemaName: str
        :param _SequenceName: This value is valid only when PrivilegeName is SequencePrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type SequenceName: str
        :param _ProcedureName: This value is valid only when PrivilegeName is ProcedurePrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type ProcedureName: str
        :param _TypeName: This value is valid only when PrivilegeName is TypePrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type TypeName: str
        :param _FunctionName: This value is valid only when PrivilegeName is FunctionPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type FunctionName: str
        :param _ViewName: This value is valid only when PrivilegeName is ViewPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type ViewName: str
        :param _MatviewName: This value is valid only when PrivilegeName is MatviewPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :type MatviewName: str
        """
        self._PrivilegeName = None
        self._Privileges = None
        self._Database = None
        self._TableName = None
        self._ColumnName = None
        self._SchemaName = None
        self._SequenceName = None
        self._ProcedureName = None
        self._TypeName = None
        self._FunctionName = None
        self._ViewName = None
        self._MatviewName = None

    @property
    def PrivilegeName(self):
        r"""Permission name. Currently supported options:
GlobalPrivileges
DatabasePrivileges
TablePrivileges
ColumnPrivileges

When the permission is DatabasePrivileges, the database name must be specified through the Database parameter;

When the permission is TablePrivileges, the database name and the table name in the database must be specified through the Database and TableName parameters;

When the permission is ColumnPrivileges, the database, the table name in the database, and the column name in the table must be specified through the Database, TableName, and CoulmnName parameters.
        :rtype: str
        """
        return self._PrivilegeName

    @PrivilegeName.setter
    def PrivilegeName(self, PrivilegeName):
        self._PrivilegeName = PrivilegeName

    @property
    def Privileges(self):
        r"""List of permissions.
For Mysql, the optional permission values are:

1. For GlobalPrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","DELETE","CREATE", "PROCESS", "DROP","REFERENCES","INDEX","ALTER","SHOW DATABASES","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER".
Note: If this parameter is not passed, the permission will be cleared.

2. For DatabasePrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER".
Note: If this parameter is not passed, the permission will be cleared.

3. For TablePrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE VIEW","SHOW VIEW", "TRIGGER".
Note: If this parameter is not passed, the permission will be cleared.

4. For ColumnPrivileges, the optional permission values are: "SELECT","INSERT","UPDATE","REFERENCES".
Note: If this parameter is not passed, the permission will be cleared.
        :rtype: list of str
        """
        return self._Privileges

    @Privileges.setter
    def Privileges(self, Privileges):
        self._Privileges = Privileges

    @property
    def Database(self):
        r"""This value is valid only when PrivilegeName is DatabasePrivileges.
        :rtype: str
        """
        return self._Database

    @Database.setter
    def Database(self, Database):
        self._Database = Database

    @property
    def TableName(self):
        r"""This value is valid only when PrivilegeName is TablePrivileges, and in this case, Database must be filled in to explicitly specify the database instance.
        :rtype: str
        """
        return self._TableName

    @TableName.setter
    def TableName(self, TableName):
        self._TableName = TableName

    @property
    def ColumnName(self):
        r"""This value is valid only when PrivilegeName is ColumnPrivileges, and in this case, the following must be filled in:
Database - explicitly specifies the database instance.
TableName - explicitly specifies the table.
        :rtype: str
        """
        return self._ColumnName

    @ColumnName.setter
    def ColumnName(self, ColumnName):
        self._ColumnName = ColumnName

    @property
    def SchemaName(self):
        r"""This value is valid only when PrivilegeName is SchemaPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._SchemaName

    @SchemaName.setter
    def SchemaName(self, SchemaName):
        self._SchemaName = SchemaName

    @property
    def SequenceName(self):
        r"""This value is valid only when PrivilegeName is SequencePrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._SequenceName

    @SequenceName.setter
    def SequenceName(self, SequenceName):
        self._SequenceName = SequenceName

    @property
    def ProcedureName(self):
        r"""This value is valid only when PrivilegeName is ProcedurePrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._ProcedureName

    @ProcedureName.setter
    def ProcedureName(self, ProcedureName):
        self._ProcedureName = ProcedureName

    @property
    def TypeName(self):
        r"""This value is valid only when PrivilegeName is TypePrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._TypeName

    @TypeName.setter
    def TypeName(self, TypeName):
        self._TypeName = TypeName

    @property
    def FunctionName(self):
        r"""This value is valid only when PrivilegeName is FunctionPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._FunctionName

    @FunctionName.setter
    def FunctionName(self, FunctionName):
        self._FunctionName = FunctionName

    @property
    def ViewName(self):
        r"""This value is valid only when PrivilegeName is ViewPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._ViewName

    @ViewName.setter
    def ViewName(self, ViewName):
        self._ViewName = ViewName

    @property
    def MatviewName(self):
        r"""This value is valid only when PrivilegeName is MatviewPrivileges, and in this case, the following must be filled in:
Currently required only for PostgreSQL.
        :rtype: str
        """
        return self._MatviewName

    @MatviewName.setter
    def MatviewName(self, MatviewName):
        self._MatviewName = MatviewName


    def _deserialize(self, params):
        self._PrivilegeName = params.get("PrivilegeName")
        self._Privileges = params.get("Privileges")
        self._Database = params.get("Database")
        self._TableName = params.get("TableName")
        self._ColumnName = params.get("ColumnName")
        self._SchemaName = params.get("SchemaName")
        self._SequenceName = params.get("SequenceName")
        self._ProcedureName = params.get("ProcedureName")
        self._TypeName = params.get("TypeName")
        self._FunctionName = params.get("FunctionName")
        self._ViewName = params.get("ViewName")
        self._MatviewName = params.get("MatviewName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutSecretValueRequest(AbstractModel):
    r"""PutSecretValue request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the secret to which a version is to be added.</p>
        :type SecretName: str
        :param _VersionId: <p>Specifies the version number of the new secret version. This parameter is optional. If not specified, the system generates a UUID v4 and returns it through the response field VersionId.</p><p>Format: Up to 64 bytes, consisting of letters, digits, or a combination of - _ . and starting with a letter or digit.</p><p>Each call that omits VersionId generates a new version. To identify the same version or handle retries, the caller should generate and reuse VersionId. If the version number already exists, ResourceInUse.VersionIdExists is returned.</p>
        :type VersionId: str
        :param _SecretBinary: <p>Binary secret information, encoded in base64.<br>You must set either SecretBinary or SecretString, but not both.</p>
        :type SecretBinary: str
        :param _SecretString: <p>Plaintext of the text secret information (base64 encoding is not required). You must set either SecretBinary or SecretString, but not both.</p>
        :type SecretString: str
        :param _VersionStage: <p>Sets a version tag for the new version. Only Stage_Current is supported, and it is case-sensitive. This API supports custom secrets only.</p><p>Input limits: You must specify a non-empty value for either SecretString or SecretBinary, but not both.</p>
        :type VersionStage: str
        """
        self._SecretName = None
        self._VersionId = None
        self._SecretBinary = None
        self._SecretString = None
        self._VersionStage = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the secret to which a version is to be added.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Specifies the version number of the new secret version. This parameter is optional. If not specified, the system generates a UUID v4 and returns it through the response field VersionId.</p><p>Format: Up to 64 bytes, consisting of letters, digits, or a combination of - _ . and starting with a letter or digit.</p><p>Each call that omits VersionId generates a new version. To identify the same version or handle retries, the caller should generate and reuse VersionId. If the version number already exists, ResourceInUse.VersionIdExists is returned.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def SecretBinary(self):
        r"""<p>Binary secret information, encoded in base64.<br>You must set either SecretBinary or SecretString, but not both.</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>Plaintext of the text secret information (base64 encoding is not required). You must set either SecretBinary or SecretString, but not both.</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

    @property
    def VersionStage(self):
        r"""<p>Sets a version tag for the new version. Only Stage_Current is supported, and it is case-sensitive. This API supports custom secrets only.</p><p>Input limits: You must specify a non-empty value for either SecretString or SecretBinary, but not both.</p>
        :rtype: str
        """
        return self._VersionStage

    @VersionStage.setter
    def VersionStage(self, VersionStage):
        self._VersionStage = VersionStage


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._VersionStage = params.get("VersionStage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutSecretValueResponse(AbstractModel):
    r"""PutSecretValue response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Secret name.</p>
        :type SecretName: str
        :param _VersionId: <p>Newly added version number.</p>
        :type VersionId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Secret name.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Newly added version number.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._RequestId = params.get("RequestId")


class RestoreSecretRequest(AbstractModel):
    r"""RestoreSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Specifies the name of the credential to restore.
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""Specifies the name of the credential to restore.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestoreSecretResponse(AbstractModel):
    r"""RestoreSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Secret name.
        :type SecretName: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""Secret name.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class RotateProductSecretRequest(AbstractModel):
    r"""RotateProductSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Name of the credential to rotate.
        :type SecretName: str
        """
        self._SecretName = None

    @property
    def SecretName(self):
        r"""Name of the credential to rotate.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RotateProductSecretResponse(AbstractModel):
    r"""RotateProductSecret response structure.

    """

    def __init__(self):
        r"""
        :param _FlowID: This field is valid when the secret type is a cloud product secret (that is, SecretType is 1, such as MySQL, Tdsql, and other managed secrets). It returns the ID of the asynchronous rotation task.
        :type FlowID: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._FlowID = None
        self._RequestId = None

    @property
    def FlowID(self):
        r"""This field is valid when the secret type is a cloud product secret (that is, SecretType is 1, such as MySQL, Tdsql, and other managed secrets). It returns the ID of the asynchronous rotation task.
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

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
        self._FlowID = params.get("FlowID")
        self._RequestId = params.get("RequestId")


class SecretAccountInfo(AbstractModel):
    r"""Account information corresponding to the credential (username, host, version, and rotation time)

    """

    def __init__(self):
        r"""
        :param _AccountName: <p>Account name</p>
        :type AccountName: str
        :param _Host: <p>Host for account login</p>
        :type Host: list of str
        :param _Version: <p>Account status (active/pending rotation)</p>
        :type Version: str
        :param _RotatedTime: <p>Account rotation time</p>
        :type RotatedTime: str
        """
        self._AccountName = None
        self._Host = None
        self._Version = None
        self._RotatedTime = None

    @property
    def AccountName(self):
        r"""<p>Account name</p>
        :rtype: str
        """
        return self._AccountName

    @AccountName.setter
    def AccountName(self, AccountName):
        self._AccountName = AccountName

    @property
    def Host(self):
        r"""<p>Host for account login</p>
        :rtype: list of str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host

    @property
    def Version(self):
        r"""<p>Account status (active/pending rotation)</p>
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def RotatedTime(self):
        r"""<p>Account rotation time</p>
        :rtype: str
        """
        return self._RotatedTime

    @RotatedTime.setter
    def RotatedTime(self, RotatedTime):
        self._RotatedTime = RotatedTime


    def _deserialize(self, params):
        self._AccountName = params.get("AccountName")
        self._Host = params.get("Host")
        self._Version = params.get("Version")
        self._RotatedTime = params.get("RotatedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SecretMetadata(AbstractModel):
    r"""Basic information of the credential

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name</p>
        :type SecretName: str
        :param _Description: <p>Description of the credential</p>
        :type Description: str
        :param _KmsKeyId: <p>KMS KeyId used to encrypt the credential</p>
        :type KmsKeyId: str
        :param _CreateUin: <p>Creator UIN</p>
        :type CreateUin: int
        :param _Status: <p>Credential status: Enabled, Disabled, PendingDelete, Creating, Failed</p>
        :type Status: str
        :param _DeleteTime: <p>Deletion date of the credential, valid when the status is PendingDelete, in unix timestamp</p>
        :type DeleteTime: int
        :param _CreateTime: <p>Creation time of the credential, in unix timestamp</p>
        :type CreateTime: int
        :param _KmsKeyType: <p>KMS CMK type used to encrypt the credential. DEFAULT indicates the default key created by SecretsManager, and CUSTOMER indicates a user-specified key</p>
        :type KmsKeyType: str
        :param _RotationStatus: <p>1: -- Rotation enabled; 0: -- Rotation disabled</p>
        :type RotationStatus: int
        :param _NextRotationTime: <p>Start time of the next rotation, in unix timestamp</p>
        :type NextRotationTime: int
        :param _SecretType: <p>0: -- User-defined credential; <br>1: -- Cloud product credential; <br>2: -- SSH key pair credential; <br>3: -- Cloud API key pair credential; <br>4: -- Redis credential;</p>
        :type SecretType: int
        :param _ProductName: <p>Cloud product name, effective only when SecretType is 1, that is, the credential type is cloud product credential</p>
        :type ProductName: str
        :param _ResourceName: <p>Effective when the credential type is SSH key pair credential, used to indicate the name of the SSH key pair credential.</p>
        :type ResourceName: str
        :param _ProjectID: <p>Effective when the credential type is SSH key pair credential, used to indicate the project ID to which the SSH key pair belongs.</p>
        :type ProjectID: int
        :param _AssociatedInstanceIDs: <p>Effective when the credential type is SSH key pair credential, used to indicate the ID of the CVM instance associated with the SSH key pair.</p>
        :type AssociatedInstanceIDs: list of str
        :param _TargetUin: <p>Effective when the credential type is cloud API key pair credential, used to indicate the UIN of the user to which the cloud API key pair belongs.</p>
        :type TargetUin: int
        :param _RotationFrequency: <p>Rotation frequency, in days, effective when rotation is enabled.</p>
        :type RotationFrequency: int
        :param _ResourceID: <p>ID of the cloud product instance corresponding to the cloud product credential.</p>
        :type ResourceID: str
        :param _RotationBeginTime: <p>User-specified start time of rotation.</p>
        :type RotationBeginTime: str
        :param _EncryptType: <p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Soft key encryption</li></ul><p>Default value: 0</p>
        :type EncryptType: int
        :param _EncryptSwitching: <p>Credential key encryption switching in progress</p>
        :type EncryptSwitching: bool
        :param _CreateUinString: <p>Creator UIN string</p>
        :type CreateUinString: str
        :param _TargetUinString: <p>Owner UIN string</p><p>Used for compatibility with uint64 to prevent precision loss</p>
        :type TargetUinString: str
        """
        self._SecretName = None
        self._Description = None
        self._KmsKeyId = None
        self._CreateUin = None
        self._Status = None
        self._DeleteTime = None
        self._CreateTime = None
        self._KmsKeyType = None
        self._RotationStatus = None
        self._NextRotationTime = None
        self._SecretType = None
        self._ProductName = None
        self._ResourceName = None
        self._ProjectID = None
        self._AssociatedInstanceIDs = None
        self._TargetUin = None
        self._RotationFrequency = None
        self._ResourceID = None
        self._RotationBeginTime = None
        self._EncryptType = None
        self._EncryptSwitching = None
        self._CreateUinString = None
        self._TargetUinString = None

    @property
    def SecretName(self):
        r"""<p>Credential name</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Description(self):
        r"""<p>Description of the credential</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>KMS KeyId used to encrypt the credential</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def CreateUin(self):
        r"""<p>Creator UIN</p>
        :rtype: int
        """
        return self._CreateUin

    @CreateUin.setter
    def CreateUin(self, CreateUin):
        self._CreateUin = CreateUin

    @property
    def Status(self):
        r"""<p>Credential status: Enabled, Disabled, PendingDelete, Creating, Failed</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def DeleteTime(self):
        r"""<p>Deletion date of the credential, valid when the status is PendingDelete, in unix timestamp</p>
        :rtype: int
        """
        return self._DeleteTime

    @DeleteTime.setter
    def DeleteTime(self, DeleteTime):
        self._DeleteTime = DeleteTime

    @property
    def CreateTime(self):
        r"""<p>Creation time of the credential, in unix timestamp</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def KmsKeyType(self):
        r"""<p>KMS CMK type used to encrypt the credential. DEFAULT indicates the default key created by SecretsManager, and CUSTOMER indicates a user-specified key</p>
        :rtype: str
        """
        return self._KmsKeyType

    @KmsKeyType.setter
    def KmsKeyType(self, KmsKeyType):
        self._KmsKeyType = KmsKeyType

    @property
    def RotationStatus(self):
        r"""<p>1: -- Rotation enabled; 0: -- Rotation disabled</p>
        :rtype: int
        """
        return self._RotationStatus

    @RotationStatus.setter
    def RotationStatus(self, RotationStatus):
        self._RotationStatus = RotationStatus

    @property
    def NextRotationTime(self):
        r"""<p>Start time of the next rotation, in unix timestamp</p>
        :rtype: int
        """
        return self._NextRotationTime

    @NextRotationTime.setter
    def NextRotationTime(self, NextRotationTime):
        self._NextRotationTime = NextRotationTime

    @property
    def SecretType(self):
        r"""<p>0: -- User-defined credential; <br>1: -- Cloud product credential; <br>2: -- SSH key pair credential; <br>3: -- Cloud API key pair credential; <br>4: -- Redis credential;</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def ProductName(self):
        r"""<p>Cloud product name, effective only when SecretType is 1, that is, the credential type is cloud product credential</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def ResourceName(self):
        r"""<p>Effective when the credential type is SSH key pair credential, used to indicate the name of the SSH key pair credential.</p>
        :rtype: str
        """
        return self._ResourceName

    @ResourceName.setter
    def ResourceName(self, ResourceName):
        self._ResourceName = ResourceName

    @property
    def ProjectID(self):
        r"""<p>Effective when the credential type is SSH key pair credential, used to indicate the project ID to which the SSH key pair belongs.</p>
        :rtype: int
        """
        return self._ProjectID

    @ProjectID.setter
    def ProjectID(self, ProjectID):
        self._ProjectID = ProjectID

    @property
    def AssociatedInstanceIDs(self):
        r"""<p>Effective when the credential type is SSH key pair credential, used to indicate the ID of the CVM instance associated with the SSH key pair.</p>
        :rtype: list of str
        """
        return self._AssociatedInstanceIDs

    @AssociatedInstanceIDs.setter
    def AssociatedInstanceIDs(self, AssociatedInstanceIDs):
        self._AssociatedInstanceIDs = AssociatedInstanceIDs

    @property
    def TargetUin(self):
        r"""<p>Effective when the credential type is cloud API key pair credential, used to indicate the UIN of the user to which the cloud API key pair belongs.</p>
        :rtype: int
        """
        return self._TargetUin

    @TargetUin.setter
    def TargetUin(self, TargetUin):
        self._TargetUin = TargetUin

    @property
    def RotationFrequency(self):
        r"""<p>Rotation frequency, in days, effective when rotation is enabled.</p>
        :rtype: int
        """
        return self._RotationFrequency

    @RotationFrequency.setter
    def RotationFrequency(self, RotationFrequency):
        self._RotationFrequency = RotationFrequency

    @property
    def ResourceID(self):
        r"""<p>ID of the cloud product instance corresponding to the cloud product credential.</p>
        :rtype: str
        """
        return self._ResourceID

    @ResourceID.setter
    def ResourceID(self, ResourceID):
        self._ResourceID = ResourceID

    @property
    def RotationBeginTime(self):
        r"""<p>User-specified start time of rotation.</p>
        :rtype: str
        """
        return self._RotationBeginTime

    @RotationBeginTime.setter
    def RotationBeginTime(self, RotationBeginTime):
        self._RotationBeginTime = RotationBeginTime

    @property
    def EncryptType(self):
        r"""<p>Credential encryption type</p><p>Valid values:</p><ul><li>0: KMS key encryption</li><li>1: Soft key encryption</li></ul><p>Default value: 0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def EncryptSwitching(self):
        r"""<p>Credential key encryption switching in progress</p>
        :rtype: bool
        """
        return self._EncryptSwitching

    @EncryptSwitching.setter
    def EncryptSwitching(self, EncryptSwitching):
        self._EncryptSwitching = EncryptSwitching

    @property
    def CreateUinString(self):
        r"""<p>Creator UIN string</p>
        :rtype: str
        """
        return self._CreateUinString

    @CreateUinString.setter
    def CreateUinString(self, CreateUinString):
        self._CreateUinString = CreateUinString

    @property
    def TargetUinString(self):
        r"""<p>Owner UIN string</p><p>Used for compatibility with uint64 to prevent precision loss</p>
        :rtype: str
        """
        return self._TargetUinString

    @TargetUinString.setter
    def TargetUinString(self, TargetUinString):
        self._TargetUinString = TargetUinString


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        self._CreateUin = params.get("CreateUin")
        self._Status = params.get("Status")
        self._DeleteTime = params.get("DeleteTime")
        self._CreateTime = params.get("CreateTime")
        self._KmsKeyType = params.get("KmsKeyType")
        self._RotationStatus = params.get("RotationStatus")
        self._NextRotationTime = params.get("NextRotationTime")
        self._SecretType = params.get("SecretType")
        self._ProductName = params.get("ProductName")
        self._ResourceName = params.get("ResourceName")
        self._ProjectID = params.get("ProjectID")
        self._AssociatedInstanceIDs = params.get("AssociatedInstanceIDs")
        self._TargetUin = params.get("TargetUin")
        self._RotationFrequency = params.get("RotationFrequency")
        self._ResourceID = params.get("ResourceID")
        self._RotationBeginTime = params.get("RotationBeginTime")
        self._EncryptType = params.get("EncryptType")
        self._EncryptSwitching = params.get("EncryptSwitching")
        self._CreateUinString = params.get("CreateUinString")
        self._TargetUinString = params.get("TargetUinString")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Tag(AbstractModel):
    r"""Tag key and tag value.

    """

    def __init__(self):
        r"""
        :param _TagKey: Tag key.
        :type TagKey: str
        :param _TagValue: Tag value.
        :type TagValue: str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""Tag key.
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""Tag value.
        :rtype: str
        """
        return self._TagValue

    @TagValue.setter
    def TagValue(self, TagValue):
        self._TagValue = TagValue


    def _deserialize(self, params):
        self._TagKey = params.get("TagKey")
        self._TagValue = params.get("TagValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TagFilter(AbstractModel):
    r"""Tag filter

    """

    def __init__(self):
        r"""
        :param _TagKey: Tag key.
        :type TagKey: str
        :param _TagValue: Tag value.
        :type TagValue: list of str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""Tag key.
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""Tag value.
        :rtype: list of str
        """
        return self._TagValue

    @TagValue.setter
    def TagValue(self, TagValue):
        self._TagValue = TagValue


    def _deserialize(self, params):
        self._TagKey = params.get("TagKey")
        self._TagValue = params.get("TagValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDescriptionRequest(AbstractModel):
    r"""UpdateDescription request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Specifies the name of the credential whose description is to be updated.
        :type SecretName: str
        :param _Description: New description, with a maximum length of 2048 bytes.
        :type Description: str
        """
        self._SecretName = None
        self._Description = None

    @property
    def SecretName(self):
        r"""Specifies the name of the credential whose description is to be updated.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Description(self):
        r"""New description, with a maximum length of 2048 bytes.
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDescriptionResponse(AbstractModel):
    r"""UpdateDescription response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Secret name.
        :type SecretName: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""Secret name.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class UpdateRotationStatusRequest(AbstractModel):
    r"""UpdateRotationStatus request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: Name of the cloud product credential.
        :type SecretName: str
        :param _EnableRotation: Indicates whether rotation is enabled.
true -- rotation is enabled;
false -- rotation is disabled.
        :type EnableRotation: bool
        :param _Frequency: Rotation period in days. Valid range: 30 to 365.
        :type Frequency: int
        :param _RotationBeginTime: User-defined expected rotation start time in the format of 2006-01-02 15:04:05.
If EnableRotation is true and RotationBeginTime is not specified, the current time is used by default.
        :type RotationBeginTime: str
        """
        self._SecretName = None
        self._EnableRotation = None
        self._Frequency = None
        self._RotationBeginTime = None

    @property
    def SecretName(self):
        r"""Name of the cloud product credential.
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def EnableRotation(self):
        r"""Indicates whether rotation is enabled.
true -- rotation is enabled;
false -- rotation is disabled.
        :rtype: bool
        """
        return self._EnableRotation

    @EnableRotation.setter
    def EnableRotation(self, EnableRotation):
        self._EnableRotation = EnableRotation

    @property
    def Frequency(self):
        r"""Rotation period in days. Valid range: 30 to 365.
        :rtype: int
        """
        return self._Frequency

    @Frequency.setter
    def Frequency(self, Frequency):
        self._Frequency = Frequency

    @property
    def RotationBeginTime(self):
        r"""User-defined expected rotation start time in the format of 2006-01-02 15:04:05.
If EnableRotation is true and RotationBeginTime is not specified, the current time is used by default.
        :rtype: str
        """
        return self._RotationBeginTime

    @RotationBeginTime.setter
    def RotationBeginTime(self, RotationBeginTime):
        self._RotationBeginTime = RotationBeginTime


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._EnableRotation = params.get("EnableRotation")
        self._Frequency = params.get("Frequency")
        self._RotationBeginTime = params.get("RotationBeginTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRotationStatusResponse(AbstractModel):
    r"""UpdateRotationStatus response structure.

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


class UpdateSecretRequest(AbstractModel):
    r"""UpdateSecret request structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Specifies the name of the credential content to update.</p>
        :type SecretName: str
        :param _VersionId: <p>Specifies the existing version number whose content is to be updated or version label is to be set. This parameter is required.</p><p>If VersionStage is specified, the label is migrated to this version. If the target version does not exist, ResourceNotFound is returned. If the credential is in the PendingCreate or CreateFailed state, FailedOperation is returned.</p>
        :type VersionId: str
        :param _SecretBinary: <p>New binary credential content, which must be Base64-encoded. Only custom credentials support content update through this API.</p><p>Input limits: If VersionStage is not specified, one and only one of SecretString and SecretBinary must be non-empty. If VersionStage is specified, both can be omitted to only migrate the label, but they cannot be non-empty at the same time. For cloud product credentials and Redis/MongoDB credentials, both fields must be omitted.</p>
        :type SecretBinary: str
        :param _SecretString: <p>New text credential content, which does not need to be Base64-encoded. Only custom credentials support content update through this API.</p><p>Input limits: If VersionStage is not specified, one and only one of SecretString and SecretBinary must be non-empty. If VersionStage is specified, both can be omitted to only migrate the label, but they cannot be non-empty at the same time. For cloud product credentials and Redis/MongoDB credentials, both fields must be omitted.</p>
        :type SecretString: str
        :param _VersionStage: <p>Sets or migrates the Stage_Current label to the existing version specified by VersionId. This parameter is case-sensitive.</p><p>Input limits: This parameter supports custom credentials, cloud product credentials, and Redis/MongoDB credentials. VersionId is required.</p><p>For custom credentials, you can set only the label or update the content at the same time. SecretString and SecretBinary cannot be non-empty at the same time. For cloud product credentials and Redis/MongoDB credentials, only label operations are supported, and both content fields must be omitted. The label is bound to the version number, and the original rotation process remains unchanged. Binding a historical version does not guarantee that the account and password are still valid.</p>
        :type VersionStage: str
        """
        self._SecretName = None
        self._VersionId = None
        self._SecretBinary = None
        self._SecretString = None
        self._VersionStage = None

    @property
    def SecretName(self):
        r"""<p>Specifies the name of the credential content to update.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Specifies the existing version number whose content is to be updated or version label is to be set. This parameter is required.</p><p>If VersionStage is specified, the label is migrated to this version. If the target version does not exist, ResourceNotFound is returned. If the credential is in the PendingCreate or CreateFailed state, FailedOperation is returned.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def SecretBinary(self):
        r"""<p>New binary credential content, which must be Base64-encoded. Only custom credentials support content update through this API.</p><p>Input limits: If VersionStage is not specified, one and only one of SecretString and SecretBinary must be non-empty. If VersionStage is specified, both can be omitted to only migrate the label, but they cannot be non-empty at the same time. For cloud product credentials and Redis/MongoDB credentials, both fields must be omitted.</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>New text credential content, which does not need to be Base64-encoded. Only custom credentials support content update through this API.</p><p>Input limits: If VersionStage is not specified, one and only one of SecretString and SecretBinary must be non-empty. If VersionStage is specified, both can be omitted to only migrate the label, but they cannot be non-empty at the same time. For cloud product credentials and Redis/MongoDB credentials, both fields must be omitted.</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

    @property
    def VersionStage(self):
        r"""<p>Sets or migrates the Stage_Current label to the existing version specified by VersionId. This parameter is case-sensitive.</p><p>Input limits: This parameter supports custom credentials, cloud product credentials, and Redis/MongoDB credentials. VersionId is required.</p><p>For custom credentials, you can set only the label or update the content at the same time. SecretString and SecretBinary cannot be non-empty at the same time. For cloud product credentials and Redis/MongoDB credentials, only label operations are supported, and both content fields must be omitted. The label is bound to the version number, and the original rotation process remains unchanged. Binding a historical version does not guarantee that the account and password are still valid.</p>
        :rtype: str
        """
        return self._VersionStage

    @VersionStage.setter
    def VersionStage(self, VersionStage):
        self._VersionStage = VersionStage


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._VersionStage = params.get("VersionStage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateSecretResponse(AbstractModel):
    r"""UpdateSecret response structure.

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>Credential name.</p>
        :type SecretName: str
        :param _VersionId: <p>Credential version number.</p>
        :type VersionId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>Credential name.</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>Credential version number.</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._RequestId = params.get("RequestId")


class VersionInfo(AbstractModel):
    r"""List of secret version numbers

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>Version number</p>
        :type VersionId: str
        :param _CreateTime: <p>Creation time, unix timestamp.</p>
        :type CreateTime: int
        :param _VersionStages: <p>List of public version tags held by this version, used to view tag targets.</p><p>Custom, cloud product, and Redis/MongoDB secrets return this field in the version list, containing only Stage_Current. An empty array [] is returned when there are no tags.</p>
        :type VersionStages: list of str
        """
        self._VersionId = None
        self._CreateTime = None
        self._VersionStages = None

    @property
    def VersionId(self):
        r"""<p>Version number</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def CreateTime(self):
        r"""<p>Creation time, unix timestamp.</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def VersionStages(self):
        r"""<p>List of public version tags held by this version, used to view tag targets.</p><p>Custom, cloud product, and Redis/MongoDB secrets return this field in the version list, containing only Stage_Current. An empty array [] is returned when there are no tags.</p>
        :rtype: list of str
        """
        return self._VersionStages

    @VersionStages.setter
    def VersionStages(self, VersionStages):
        self._VersionStages = VersionStages


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._CreateTime = params.get("CreateTime")
        self._VersionStages = params.get("VersionStages")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        