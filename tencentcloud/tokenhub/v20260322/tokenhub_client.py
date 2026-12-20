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

import json

from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException
from tencentcloud.common.abstract_client import AbstractClient
from tencentcloud.tokenhub.v20260322 import models


class TokenhubClient(AbstractClient):
    _apiVersion = '2026-03-22'
    _endpoint = 'tokenhub.intl.tencentcloudapi.com'
    _service = 'tokenhub'


    def CreateApiKey(self, request):
        r"""Create an API key.

        Create an API key. The API Key ID will be returned upon success. Specify the platform type, binding method, and initial status.

        :param request: Request instance for CreateApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.CreateApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateGlossary(self, request):
        r"""This API is used to create a termbase. A single user can create up to 50 termbases by default.

        Create a new translation termbase in this application to map terms from a custom source language to a target language. Return the termbase ID upon success. You can use this ID to carry out other management operations on terminology entries.

        :param request: Request instance for CreateGlossary.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateGlossary", params, headers=headers)
            response = json.loads(body)
            model = models.CreateGlossaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateGlossaryEntries(self, request):
        r"""Batch create terminology entries.

        Batch create terminology entries in a specified termbase. Up to 100 entries can be created at a time.
        A termbase can contain up to 10,000 term pairs by default.

        :param request: Request instance for CreateGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.CreateGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTokenPlanApiKeys(self, request):
        r"""This API is used to create TokenPlan API keys in batches.

        Import a name prefix and quantity to automatically generate names in the `{Api Key Name}-{serial number}` format (for example, aaa-1, aaa-2). Duplicate names are allowed. Partial success is supported for up to 100 entries.

        :param request: Request instance for CreateTokenPlanApiKeys.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanApiKeysRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanApiKeysResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTokenPlanApiKeys", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTokenPlanApiKeysResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTokenPlanTeamOrderAndBuy(self, request):
        r"""Purchase a package (reactivating an expired package renewal is also implemented through this API, and the expired package teamId is required. Note: after the renewal is successful, the total cycle count (TotalCycles) of the package will include historical cycles. The actual effective cycle of the package is based on the effective time (StartTime) and expiration time (ExpireTime)).

        Initiate an order for a TokenPlan package and complete payment. Return the order ID and associated sub-orders and resource information upon success.

        :param request: Request instance for CreateTokenPlanTeamOrderAndBuy.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanTeamOrderAndBuyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanTeamOrderAndBuyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTokenPlanTeamOrderAndBuy", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTokenPlanTeamOrderAndBuyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteApiKey(self, request):
        r"""Delete the specified API key and clean up associated model binding relationships.

        :param request: Request instance for DeleteApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEndpoint(self, request):
        r"""This API is used to delete an inference service.

        This API is used to delete a specified reasoning server endpoint. This operation is irreversible. After calling the API, if the corresponding endpoint cannot be queried through the DescribeEndpoint API, it indicates successful deletion.

        :param request: Request instance for DeleteEndpoint.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteEndpointRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteEndpointResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEndpoint", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEndpointResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteGlossary(self, request):
        r"""Delete a termbase.

        Deletes a specified Termbase and all its terminology entries. The deletion is idempotent and returns success for a non-existing Termbase. After calling the API, if the corresponding Termbase cannot be queried through the DescribeGlossaries API, it indicates successful deletion.

        :param request: Request instance for DeleteGlossary.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteGlossary", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteGlossaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteGlossaryEntries(self, request):
        r"""Delete terminology entries in batches.

        Delete terminology entries in batches under a specified termbase. Delete up to 200 entries at a time. If the termbase does not exist or is not within this application, a ResourceNotFound error is returned.

        :param request: Request instance for DeleteGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTokenPlanApiKey(self, request):
        r"""Delete the TokenPlan API key.

        Simultaneously delete the limit center sub-limit package and notify the Notification Gateway to purge cache.

        :param request: Request instance for DeleteTokenPlanApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteTokenPlanApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteTokenPlanApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTokenPlanApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTokenPlanApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeApiKey(self, request):
        r"""This API is used to query the details of an API key by API Key ID or key value and return the plaintext key. You need to import at least one of ApiKeyId and ApiKey, preferentially use ApiKeyId.

        :param request: Request instance for DescribeApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeApiKeyList(self, request):
        r"""Query the API key list.

        This API is used to check the current user's API key list with masking display of key values. Pagination, filtering, and sorting are supported.

        :param request: Request instance for DescribeApiKeyList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeApiKeyList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeApiKeyListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEndpoint(self, request):
        r"""Query inference service details.

        This API is used to query detailed information of an inference service by its ID, including billing information, free quota, and API call address.

        :param request: Request instance for DescribeEndpoint.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeEndpointRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeEndpointResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEndpoint", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEndpointResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGlossaries(self, request):
        r"""Query the terminology repository list.

        Query the termbase list under this application. Pagination, filtering, and sorting are supported.

        :param request: Request instance for DescribeGlossaries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossariesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossariesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGlossaries", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGlossariesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGlossaryEntries(self, request):
        r"""Query the terminology entry list.

        Query specified terminology entries in a termbase. Pagination is supported.

        :param request: Request instance for DescribeGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelCapabilityList(self, request):
        r"""Queries the model capability list.

        This API is used to query the ability list of all models or a specified model with pagination.

        :param request: Request instance for DescribeModelCapabilityList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelCapabilityListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelCapabilityListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelCapabilityList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelCapabilityListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelEndpointList(self, request):
        r"""This API is used to query the model access point list.

        Display an overview of access points for all online text type models based on the model, support conditional filtering by status, billing mode, and Create Source, and use Offset/Limit for pagination.

        :param request: Request instance for DescribeModelEndpointList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelEndpointListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelEndpointListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelEndpointList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelEndpointListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelList(self, request):
        r"""Queries the model list.

        Support filtering by model ID, model name, and other conditions, with pagination and sorting.

        :param request: Request instance for DescribeModelList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelQuota(self, request):
        r"""Query the TPM and QPM quota upper limits of a specified model.

        :param request: Request instance for DescribeModelQuota.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelQuotaRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelQuotaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelQuota", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelQuotaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlan(self, request):
        r"""Query the TokenPlan package details.

        Return the package basic info and the remaining quota of the package.

        :param request: Request instance for DescribeTokenPlan.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlan", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKey(self, request):
        r"""Query TokenPlan APIKey details.

        Return the complete APIKey information (including the plaintext key) and the remaining quota of the sub-quota package.

        :param request: Request instance for DescribeTokenPlanApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKeyList(self, request):
        r"""Query the list of Token Plan API keys.

        Returns the API key list under a specified package. Keys are masked. Root accounts can view all keys, while sub-accounts can only view keys created by themselves.

        :param request: Request instance for DescribeTokenPlanApiKeyList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKeyList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeyListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKeySecret(self, request):
        r"""Query the TokenPlan APIKey (plaintext).

        Return the plaintext key value of the designated APIKey. Keep it safe.

        :param request: Request instance for DescribeTokenPlanApiKeySecret.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeySecretRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeySecretResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKeySecret", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeySecretResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKeyUsageDetail(self, request):
        r"""Query the API call details of TokenPlan APIKey.

        This API is used to query call details under a package from CLS log service, filter by team_id, and support cursor-based pagination.

        :param request: Request instance for DescribeTokenPlanApiKeyUsageDetail.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyUsageDetailRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyUsageDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKeyUsageDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeyUsageDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanList(self, request):
        r"""Query the list of TokenPlan package options.

        Supports pagination, filtering, and sorting. Root accounts can view all packages, while sub-accounts can only view packages created by themselves. Returned results include the main limit package details associated with each package in the limit center.

        :param request: Request instance for DescribeTokenPlanList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanPersonalPackage(self, request):
        r"""Query the details of a personal edition plan.

        Queries the status, limit, and renewal information of the personal edition Token Plan package for a specified product type.

        :param request: Request instance for DescribeTokenPlanPersonalPackage.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanPersonalPackageRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanPersonalPackageResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanPersonalPackage", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanPersonalPackageResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUsageRankList(self, request):
        r"""Query the usage ranking list.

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

        :param request: Request instance for DescribeUsageRankList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeUsageRankListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeUsageRankListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUsageRankList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUsageRankListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyApiKeyBindings(self, request):
        r"""Update API key binding.

        Update the binding relationship and binding type of an API key. When BindType is all, Bindings must be empty. When BindType includes custom, Bindings is the bound list.

        :param request: Request instance for ModifyApiKeyBindings.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyBindingsRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyBindingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApiKeyBindings", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyApiKeyBindingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyApiKeyInfo(self, request):
        r"""Update API key information.

        This API is used to update the remark information, IP allowlist, and Token quota of an API key. To modify the quota, the QuotaDesired parameter is recommended. If all optional parameters are not passed, no modification is made.

        :param request: Request instance for ModifyApiKeyInfo.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyInfoRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApiKeyInfo", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyApiKeyInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyApiKeyStatus(self, request):
        r"""Update the enable or disable status of an API key.

        :param request: Request instance for ModifyApiKeyStatus.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyStatusRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApiKeyStatus", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyApiKeyStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyGlossaryEntries(self, request):
        r"""Batch modify terminology entries.

        Batch modify terminology entries in a specified termbase. Up to 200 entries can be modified at a time.

        :param request: Request instance for ModifyGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyTokenPlanApiKey(self, request):
        r"""Modify the TokenPlan APIKey configuration (gateway focus field).

        After modification, automatically notify the gateway to update the cache and sync the limit center.

        :param request: Request instance for ModifyTokenPlanApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyTokenPlanApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyTokenPlanApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyTokenPlanApiKeySecret(self, request):
        r"""Reset the TokenPlan APIKey.

        Regenerate the key value. The key version increments and the old key expires immediately. The API Key ID remains unchanged. After resetting, the new key can be queried through DescribeTokenPlanApiKeySecret.

        :param request: Request instance for ModifyTokenPlanApiKeySecret.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeySecretRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeySecretResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyTokenPlanApiKeySecret", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyTokenPlanApiKeySecretResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RenewTokenPlanTeamOrder(self, request):
        r"""Renew a package.

        Initiate a renewal order for an existing Token Plan package and complete payment. Return the order ID and associated sub-orders and resource information upon success.

        :param request: Request instance for RenewTokenPlanTeamOrder.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.RenewTokenPlanTeamOrderRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.RenewTokenPlanTeamOrderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RenewTokenPlanTeamOrder", params, headers=headers)
            response = json.loads(body)
            model = models.RenewTokenPlanTeamOrderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpgradeTokenPlanTeamOrder(self, request):
        r"""Upgrade the package.

        Initiate an upgrade order for an existing Token Plan package and complete payment to expand point or token limits. Return the order ID and associated sub-orders and resource information upon success. The new limit must be greater than the current limit.

        :param request: Request instance for UpgradeTokenPlanTeamOrder.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.UpgradeTokenPlanTeamOrderRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UpgradeTokenPlanTeamOrderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpgradeTokenPlanTeamOrder", params, headers=headers)
            response = json.loads(body)
            model = models.UpgradeTokenPlanTeamOrderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))