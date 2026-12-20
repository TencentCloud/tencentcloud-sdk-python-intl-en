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
from tencentcloud.tokenhub.v20260322 import models
from typing import Dict


class TokenhubClient(AbstractClient):
    _apiVersion = '2026-03-22'
    _endpoint = 'tokenhub.intl.tencentcloudapi.com'
    _service = 'tokenhub'

    async def CreateApiKey(
            self,
            request: models.CreateApiKeyRequest,
            opts: Dict = None,
    ) -> models.CreateApiKeyResponse:
        """
        Create an API key.

        Create an API key. The API Key ID will be returned upon success. Specify the platform type, binding method, and initial status.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateApiKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateApiKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGlossary(
            self,
            request: models.CreateGlossaryRequest,
            opts: Dict = None,
    ) -> models.CreateGlossaryResponse:
        """
        This API is used to create a termbase. A single user can create up to 50 termbases by default.

        Create a new translation termbase in this application to map terms from a custom source language to a target language. Return the termbase ID upon success. You can use this ID to carry out other management operations on terminology entries.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGlossary"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGlossaryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGlossaryEntries(
            self,
            request: models.CreateGlossaryEntriesRequest,
            opts: Dict = None,
    ) -> models.CreateGlossaryEntriesResponse:
        """
        Batch create terminology entries.

        Batch create terminology entries in a specified termbase. Up to 100 entries can be created at a time.
        A termbase can contain up to 10,000 term pairs by default.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGlossaryEntries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGlossaryEntriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTokenPlanApiKeys(
            self,
            request: models.CreateTokenPlanApiKeysRequest,
            opts: Dict = None,
    ) -> models.CreateTokenPlanApiKeysResponse:
        """
        This API is used to create TokenPlan API keys in batches.

        Import a name prefix and quantity to automatically generate names in the `{Api Key Name}-{serial number}` format (for example, aaa-1, aaa-2). Duplicate names are allowed. Partial success is supported for up to 100 entries.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTokenPlanApiKeys"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTokenPlanApiKeysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTokenPlanTeamOrderAndBuy(
            self,
            request: models.CreateTokenPlanTeamOrderAndBuyRequest,
            opts: Dict = None,
    ) -> models.CreateTokenPlanTeamOrderAndBuyResponse:
        """
        Purchase a package (reactivating an expired package renewal is also implemented through this API, and the expired package teamId is required. Note: after the renewal is successful, the total cycle count (TotalCycles) of the package will include historical cycles. The actual effective cycle of the package is based on the effective time (StartTime) and expiration time (ExpireTime)).

        Initiate an order for a TokenPlan package and complete payment. Return the order ID and associated sub-orders and resource information upon success.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTokenPlanTeamOrderAndBuy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTokenPlanTeamOrderAndBuyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteApiKey(
            self,
            request: models.DeleteApiKeyRequest,
            opts: Dict = None,
    ) -> models.DeleteApiKeyResponse:
        """
        Delete the specified API key and clean up associated model binding relationships.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteApiKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteApiKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEndpoint(
            self,
            request: models.DeleteEndpointRequest,
            opts: Dict = None,
    ) -> models.DeleteEndpointResponse:
        """
        This API is used to delete an inference service.

        This API is used to delete a specified reasoning server endpoint. This operation is irreversible. After calling the API, if the corresponding endpoint cannot be queried through the DescribeEndpoint API, it indicates successful deletion.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEndpoint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEndpointResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGlossary(
            self,
            request: models.DeleteGlossaryRequest,
            opts: Dict = None,
    ) -> models.DeleteGlossaryResponse:
        """
        Delete a termbase.

        Deletes a specified Termbase and all its terminology entries. The deletion is idempotent and returns success for a non-existing Termbase. After calling the API, if the corresponding Termbase cannot be queried through the DescribeGlossaries API, it indicates successful deletion.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGlossary"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGlossaryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGlossaryEntries(
            self,
            request: models.DeleteGlossaryEntriesRequest,
            opts: Dict = None,
    ) -> models.DeleteGlossaryEntriesResponse:
        """
        Delete terminology entries in batches.

        Delete terminology entries in batches under a specified termbase. Delete up to 200 entries at a time. If the termbase does not exist or is not within this application, a ResourceNotFound error is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGlossaryEntries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGlossaryEntriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTokenPlanApiKey(
            self,
            request: models.DeleteTokenPlanApiKeyRequest,
            opts: Dict = None,
    ) -> models.DeleteTokenPlanApiKeyResponse:
        """
        Delete the TokenPlan API key.

        Simultaneously delete the limit center sub-limit package and notify the Notification Gateway to purge cache.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTokenPlanApiKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTokenPlanApiKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeApiKey(
            self,
            request: models.DescribeApiKeyRequest,
            opts: Dict = None,
    ) -> models.DescribeApiKeyResponse:
        """
        This API is used to query the details of an API key by API Key ID or key value and return the plaintext key. You need to import at least one of ApiKeyId and ApiKey, preferentially use ApiKeyId.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeApiKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeApiKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeApiKeyList(
            self,
            request: models.DescribeApiKeyListRequest,
            opts: Dict = None,
    ) -> models.DescribeApiKeyListResponse:
        """
        Query the API key list.

        This API is used to check the current user's API key list with masking display of key values. Pagination, filtering, and sorting are supported.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeApiKeyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeApiKeyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEndpoint(
            self,
            request: models.DescribeEndpointRequest,
            opts: Dict = None,
    ) -> models.DescribeEndpointResponse:
        """
        Query inference service details.

        This API is used to query detailed information of an inference service by its ID, including billing information, free quota, and API call address.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEndpoint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEndpointResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGlossaries(
            self,
            request: models.DescribeGlossariesRequest,
            opts: Dict = None,
    ) -> models.DescribeGlossariesResponse:
        """
        Query the terminology repository list.

        Query the termbase list under this application. Pagination, filtering, and sorting are supported.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGlossaries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGlossariesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGlossaryEntries(
            self,
            request: models.DescribeGlossaryEntriesRequest,
            opts: Dict = None,
    ) -> models.DescribeGlossaryEntriesResponse:
        """
        Query the terminology entry list.

        Query specified terminology entries in a termbase. Pagination is supported.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGlossaryEntries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGlossaryEntriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelCapabilityList(
            self,
            request: models.DescribeModelCapabilityListRequest,
            opts: Dict = None,
    ) -> models.DescribeModelCapabilityListResponse:
        """
        Queries the model capability list.

        This API is used to query the ability list of all models or a specified model with pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelCapabilityList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelCapabilityListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelEndpointList(
            self,
            request: models.DescribeModelEndpointListRequest,
            opts: Dict = None,
    ) -> models.DescribeModelEndpointListResponse:
        """
        This API is used to query the model access point list.

        Display an overview of access points for all online text type models based on the model, support conditional filtering by status, billing mode, and Create Source, and use Offset/Limit for pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelEndpointList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelEndpointListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelList(
            self,
            request: models.DescribeModelListRequest,
            opts: Dict = None,
    ) -> models.DescribeModelListResponse:
        """
        Queries the model list.

        Support filtering by model ID, model name, and other conditions, with pagination and sorting.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelQuota(
            self,
            request: models.DescribeModelQuotaRequest,
            opts: Dict = None,
    ) -> models.DescribeModelQuotaResponse:
        """
        Query the TPM and QPM quota upper limits of a specified model.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlan(
            self,
            request: models.DescribeTokenPlanRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanResponse:
        """
        Query the TokenPlan package details.

        Return the package basic info and the remaining quota of the package.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlan"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlanApiKey(
            self,
            request: models.DescribeTokenPlanApiKeyRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanApiKeyResponse:
        """
        Query TokenPlan APIKey details.

        Return the complete APIKey information (including the plaintext key) and the remaining quota of the sub-quota package.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlanApiKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanApiKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlanApiKeyList(
            self,
            request: models.DescribeTokenPlanApiKeyListRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanApiKeyListResponse:
        """
        Query the list of Token Plan API keys.

        Returns the API key list under a specified package. Keys are masked. Root accounts can view all keys, while sub-accounts can only view keys created by themselves.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlanApiKeyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanApiKeyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlanApiKeySecret(
            self,
            request: models.DescribeTokenPlanApiKeySecretRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanApiKeySecretResponse:
        """
        Query the TokenPlan APIKey (plaintext).

        Return the plaintext key value of the designated APIKey. Keep it safe.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlanApiKeySecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanApiKeySecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlanApiKeyUsageDetail(
            self,
            request: models.DescribeTokenPlanApiKeyUsageDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanApiKeyUsageDetailResponse:
        """
        Query the API call details of TokenPlan APIKey.

        This API is used to query call details under a package from CLS log service, filter by team_id, and support cursor-based pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlanApiKeyUsageDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanApiKeyUsageDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlanList(
            self,
            request: models.DescribeTokenPlanListRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanListResponse:
        """
        Query the list of TokenPlan package options.

        Supports pagination, filtering, and sorting. Root accounts can view all packages, while sub-accounts can only view packages created by themselves. Returned results include the main limit package details associated with each package in the limit center.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlanList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTokenPlanPersonalPackage(
            self,
            request: models.DescribeTokenPlanPersonalPackageRequest,
            opts: Dict = None,
    ) -> models.DescribeTokenPlanPersonalPackageResponse:
        """
        Query the details of a personal edition plan.

        Queries the status, limit, and renewal information of the personal edition Token Plan package for a specified product type.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTokenPlanPersonalPackage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTokenPlanPersonalPackageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUsageRankList(
            self,
            request: models.DescribeUsageRankListRequest,
            opts: Dict = None,
    ) -> models.DescribeUsageRankListResponse:
        """
        Query the usage ranking list.

        Metric type
        - `tokens` (default): Token usage statistics. Supports Dimension = apikey / endpoint / model.
        Returned metrics: TotalToken (total) / InputTotalToken (input) / OutputTotalToken (output) / CacheTotalToken (read cache).
        - `search`: Online search usage statistics. Supports Dimension = apikey / endpoint / model.
        Returns metrics: SearchRequestCount (search request count) / SearchCount (search engine call count).
        - `apikey_usage`: APIKey anchored usage statistics (unfolded by model or access point under an APIKey). Supports Dimension = endpoint / model.
        Returned metrics: TotalToken (total tokens) / InputTotalToken (input tokens) / OutputTotalToken (output tokens) / CacheTotalToken (read cache) / RequestCount (request count) / SuccessCount (number of successes).

        content
        -The MetricType field is used to switch metric families, and the response echoes back MetricType and MetricKeys.
        -TotalStats: The aggregated value of all objects within the time window.
        -PageStats: The aggregated value of the entire segment of objects on the current page.
        - TopList: A list of objects sorted by MetricKeys[0] in descending order, including the aggregated value for the entire period and the curve at each time point.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUsageRankList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUsageRankListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyApiKeyBindings(
            self,
            request: models.ModifyApiKeyBindingsRequest,
            opts: Dict = None,
    ) -> models.ModifyApiKeyBindingsResponse:
        """
        Update API key binding.

        Update the binding relationship and binding type of an API key. When BindType is all, Bindings must be empty. When BindType includes custom, Bindings is the bound list.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyApiKeyBindings"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyApiKeyBindingsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyApiKeyInfo(
            self,
            request: models.ModifyApiKeyInfoRequest,
            opts: Dict = None,
    ) -> models.ModifyApiKeyInfoResponse:
        """
        Update API key information.

        This API is used to update the remark information, IP allowlist, and Token quota of an API key. To modify the quota, the QuotaDesired parameter is recommended. If all optional parameters are not passed, no modification is made.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyApiKeyInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyApiKeyInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyApiKeyStatus(
            self,
            request: models.ModifyApiKeyStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyApiKeyStatusResponse:
        """
        Update the enable or disable status of an API key.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyApiKeyStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyApiKeyStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGlossaryEntries(
            self,
            request: models.ModifyGlossaryEntriesRequest,
            opts: Dict = None,
    ) -> models.ModifyGlossaryEntriesResponse:
        """
        Batch modify terminology entries.

        Batch modify terminology entries in a specified termbase. Up to 200 entries can be modified at a time.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGlossaryEntries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGlossaryEntriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyTokenPlanApiKey(
            self,
            request: models.ModifyTokenPlanApiKeyRequest,
            opts: Dict = None,
    ) -> models.ModifyTokenPlanApiKeyResponse:
        """
        Modify the TokenPlan APIKey configuration (gateway focus field).

        After modification, automatically notify the gateway to update the cache and sync the limit center.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyTokenPlanApiKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyTokenPlanApiKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyTokenPlanApiKeySecret(
            self,
            request: models.ModifyTokenPlanApiKeySecretRequest,
            opts: Dict = None,
    ) -> models.ModifyTokenPlanApiKeySecretResponse:
        """
        Reset the TokenPlan APIKey.

        Regenerate the key value. The key version increments and the old key expires immediately. The API Key ID remains unchanged. After resetting, the new key can be queried through DescribeTokenPlanApiKeySecret.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyTokenPlanApiKeySecret"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyTokenPlanApiKeySecretResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RenewTokenPlanTeamOrder(
            self,
            request: models.RenewTokenPlanTeamOrderRequest,
            opts: Dict = None,
    ) -> models.RenewTokenPlanTeamOrderResponse:
        """
        Renew a package.

        Initiate a renewal order for an existing Token Plan package and complete payment. Return the order ID and associated sub-orders and resource information upon success.
        """
        
        kwargs = {}
        kwargs["action"] = "RenewTokenPlanTeamOrder"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RenewTokenPlanTeamOrderResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpgradeTokenPlanTeamOrder(
            self,
            request: models.UpgradeTokenPlanTeamOrderRequest,
            opts: Dict = None,
    ) -> models.UpgradeTokenPlanTeamOrderResponse:
        """
        Upgrade the package.

        Initiate an upgrade order for an existing Token Plan package and complete payment to expand point or token limits. Return the order ID and associated sub-orders and resource information upon success. The new limit must be greater than the current limit.
        """
        
        kwargs = {}
        kwargs["action"] = "UpgradeTokenPlanTeamOrder"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpgradeTokenPlanTeamOrderResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)