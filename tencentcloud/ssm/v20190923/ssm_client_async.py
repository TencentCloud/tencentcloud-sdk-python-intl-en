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



from tencentcloud.common.abstract_client_async import AbstractClient
from tencentcloud.ssm.v20190923 import models
from typing import Dict


class SsmClient(AbstractClient):
    _apiVersion = '2019-09-23'
    _endpoint = 'ssm.intl.tencentcloudapi.com'
    _service = 'ssm'

    async def CreateProductSecret(
            self,
            request: models.CreateProductSecretRequest,
            opts: Dict = None,
    ) -> models.CreateProductSecretResponse:
        """
        This API is used to create a cloud product secret.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProductSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProductSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSSHKeyPairSecret(
            self,
            request: models.CreateSSHKeyPairSecretRequest,
            opts: Dict = None,
    ) -> models.CreateSSHKeyPairSecretResponse:
        """
        This API is used to create a secret for hosting an SSH key pair.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSSHKeyPairSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSSHKeyPairSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSecret(
            self,
            request: models.CreateSecretRequest,
            opts: Dict = None,
    ) -> models.CreateSecretResponse:
        """
        This API is used to create a new secret encrypted and protected by KMS. You can create up to 1,000 secrets in each Region.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateService(
            self,
            request: models.CreateServiceRequest,
            opts: Dict = None,
    ) -> models.CreateServiceResponse:
        """
        This API is used to activate the ssm service.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSecret(
            self,
            request: models.DeleteSecretRequest,
            opts: Dict = None,
    ) -> models.DeleteSecretResponse:
        """
        This API is used to delete the specified secret. You can use the RecoveryWindowInDays parameter to specify immediate deletion or scheduled deletion. For a secret scheduled for deletion, its status will be PendingDelete before the deletion date arrives, and it can be restored by calling RestoreSecret. After the specified deletion date, it will be permanently deleted. You must first disable the secret by calling DisableSecret before you can delete it (or schedule its deletion).
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSecretVersion(
            self,
            request: models.DeleteSecretVersionRequest,
            opts: Dict = None,
    ) -> models.DeleteSecretVersionResponse:
        """
        This API is used to delete a specified custom secret version. The deletion takes effect immediately. A version bound to the Stage_Current label cannot be deleted. Migrate the label to another version through UpdateSecret first.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSecretVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSecretVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAsyncRequestInfo(
            self,
            request: models.DescribeAsyncRequestInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeAsyncRequestInfoResponse:
        """
        This API is used to query the execution result of an async task.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAsyncRequestInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAsyncRequestInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRotationDetail(
            self,
            request: models.DescribeRotationDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeRotationDetailResponse:
        """
        This API is used to query the details of a secret rotation policy.
        This API is only applicable to cloud product secrets.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRotationDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRotationDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRotationHistory(
            self,
            request: models.DescribeRotationHistoryRequest,
            opts: Dict = None,
    ) -> models.DescribeRotationHistoryResponse:
        """
        This API is used to query the rotation history versions of a secret.
        This API is only applicable to cloud product secrets.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRotationHistory"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRotationHistoryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSecret(
            self,
            request: models.DescribeSecretRequest,
            opts: Dict = None,
    ) -> models.DescribeSecretResponse:
        """
        This API is used to obtain the detailed attribute information of a credential.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSupportedProducts(
            self,
            request: models.DescribeSupportedProductsRequest,
            opts: Dict = None,
    ) -> models.DescribeSupportedProductsResponse:
        """
        This API is used to query the list of supported cloud products.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSupportedProducts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSupportedProductsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DisableSecret(
            self,
            request: models.DisableSecretRequest,
            opts: Dict = None,
    ) -> models.DisableSecretResponse:
        """
        This API is used to disable a specified secret. After being disabled, the secret status is Disabled, and its plaintext cannot be obtained through the API.
        """
        
        kwargs = {}
        kwargs["action"] = "DisableSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DisableSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def EnableSecret(
            self,
            request: models.EnableSecretRequest,
            opts: Dict = None,
    ) -> models.EnableSecretResponse:
        """
        This API is used to enable a secret and set its status to Enabled. You can obtain the plaintext of the secret by calling the GetSecretValue API. A secret in the PendingDelete state cannot be enabled directly. You need to restore it by calling the RestoreSecret API before enabling it.
        """
        
        kwargs = {}
        kwargs["action"] = "EnableSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.EnableSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetRegions(
            self,
            request: models.GetRegionsRequest,
            opts: Dict = None,
    ) -> models.GetRegionsResponse:
        """
        Obtaining the List of Regions Displayed in the Console
        """
        
        kwargs = {}
        kwargs["action"] = "GetRegions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetRegionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetSSHKeyPairValue(
            self,
            request: models.GetSSHKeyPairValueRequest,
            opts: Dict = None,
    ) -> models.GetSSHKeyPairValueResponse:
        """
        This API is used to obtain the plaintext information of an SSH key pair credential.
        """
        
        kwargs = {}
        kwargs["action"] = "GetSSHKeyPairValue"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetSSHKeyPairValueResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetSecretValue(
            self,
            request: models.GetSecretValueRequest,
            opts: Dict = None,
    ) -> models.GetSecretValueResponse:
        """
        For a user-defined secret, this API is used to obtain the plaintext information of the secret by specifying the secret name and version.
        For a cloud product secret such as a Mysql secret, this API is used to obtain the plaintext information of a historical rotated secret by specifying the secret name and historical version number. To obtain the plaintext of the secret version currently in use, set the version number to SSM_Current.
        """
        
        kwargs = {}
        kwargs["action"] = "GetSecretValue"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetSecretValueResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetServiceStatus(
            self,
            request: models.GetServiceStatusRequest,
            opts: Dict = None,
    ) -> models.GetServiceStatusResponse:
        """
        This API is used to obtain the user's SecretsManager service activation status.
        """
        
        kwargs = {}
        kwargs["action"] = "GetServiceStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetServiceStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListSecretVersionIds(
            self,
            request: models.ListSecretVersionIdsRequest,
            opts: Dict = None,
    ) -> models.ListSecretVersionIdsResponse:
        """
        This API is used to obtain the version list information of a specified secret.
        """
        
        kwargs = {}
        kwargs["action"] = "ListSecretVersionIds"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListSecretVersionIdsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListSecrets(
            self,
            request: models.ListSecretsRequest,
            opts: Dict = None,
    ) -> models.ListSecretsResponse:
        """
        This API is used to obtain a detailed list of all credentials. You can specify filter fields, sorting methods, and so on.
        """
        
        kwargs = {}
        kwargs["action"] = "ListSecrets"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListSecretsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PutSecretValue(
            self,
            request: models.PutSecretValueRequest,
            opts: Dict = None,
    ) -> models.PutSecretValueResponse:
        """
        This API is used to create a version under a specified secret. Custom secrets are supported. If VersionId is not specified, the system generates a version number and returns it in the response. You can specify Stage_Current to bind a stage label to the new version.
        A secret can contain up to 10 versions. You must specify either SecretBinary or SecretString, but not both.
        """
        
        kwargs = {}
        kwargs["action"] = "PutSecretValue"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PutSecretValueResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RestoreSecret(
            self,
            request: models.RestoreSecretRequest,
            opts: Dict = None,
    ) -> models.RestoreSecretResponse:
        """
        This API is used to restore a secret that is pending deletion (in the PendingDelete state) and cancel its scheduled deletion. A secret whose scheduled deletion is canceled will be in the Disabled state. To resume using it, enable the secret by calling the EnableSecret API.
        """
        
        kwargs = {}
        kwargs["action"] = "RestoreSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RestoreSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RotateProductSecret(
            self,
            request: models.RotateProductSecretRequest,
            opts: Dict = None,
    ) -> models.RotateProductSecretResponse:
        """
        This API is used to rotate a cloud product secret or a cloud API key pair secret.
        This API is only applicable to cloud product secrets in the Enabled state or cloud API key pair secrets in the Enable state. It is not applicable to cloud product secrets or cloud API key pair secrets in other states, or to user-defined secrets.
        """
        
        kwargs = {}
        kwargs["action"] = "RotateProductSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RotateProductSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateDescription(
            self,
            request: models.UpdateDescriptionRequest,
            opts: Dict = None,
    ) -> models.UpdateDescriptionResponse:
        """
        This API is used to modify the description of a specified secret. Only secrets in the Enabled or Disabled state can be modified.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateDescription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateDescriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateRotationStatus(
            self,
            request: models.UpdateRotationStatusRequest,
            opts: Dict = None,
    ) -> models.UpdateRotationStatusResponse:
        """
        This API is used to set the rotation policy for a cloud product secret. You can set:
        Whether to enable rotation
        Rotation period
        Rotation start time
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateRotationStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateRotationStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateSecret(
            self,
            request: models.UpdateSecretRequest,
            opts: Dict = None,
    ) -> models.UpdateSecretResponse:
        """
        This API is used to update the content of a specified secret version, or to set or migrate the Stage_Current label of an existing version.
        This API is used to update secret content. It supports custom secrets, and the new content is encrypted and overwrites the original content. Setting version labels supports custom secrets, cloud product secrets, and Redis/MongoDB secrets. Cloud product secrets and Redis/MongoDB secrets only support setting or migrating labels.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateSecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateSecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)