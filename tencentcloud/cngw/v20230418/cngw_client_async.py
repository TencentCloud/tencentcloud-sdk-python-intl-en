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
from tencentcloud.cngw.v20230418 import models
from typing import Dict


class CngwClient(AbstractClient):
    _apiVersion = '2023-04-18'
    _endpoint = 'cngw.intl.tencentcloudapi.com'
    _service = 'cngw'

    async def AddCloudNativeAPIGatewayConsumerGroupAuth(
            self,
            request: models.AddCloudNativeAPIGatewayConsumerGroupAuthRequest,
            opts: Dict = None,
    ) -> models.AddCloudNativeAPIGatewayConsumerGroupAuthResponse:
        """
        This API is used to add a consumer group authorization to a resource (model API / MCP Server).
        """
        
        kwargs = {}
        kwargs["action"] = "AddCloudNativeAPIGatewayConsumerGroupAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddCloudNativeAPIGatewayConsumerGroupAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddCloudNativeAPIGatewayConsumerInGroup(
            self,
            request: models.AddCloudNativeAPIGatewayConsumerInGroupRequest,
            opts: Dict = None,
    ) -> models.AddCloudNativeAPIGatewayConsumerInGroupResponse:
        """
        This API is used to add a consumer to a consumer group.
        """
        
        kwargs = {}
        kwargs["action"] = "AddCloudNativeAPIGatewayConsumerInGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddCloudNativeAPIGatewayConsumerInGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ApplyCloudNativeAPIGatewayLLMCache(
            self,
            request: models.ApplyCloudNativeAPIGatewayLLMCacheRequest,
            opts: Dict = None,
    ) -> models.ApplyCloudNativeAPIGatewayLLMCacheResponse:
        """
        This API is used to create a cache policy for a model API.
        """
        
        kwargs = {}
        kwargs["action"] = "ApplyCloudNativeAPIGatewayLLMCache"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ApplyCloudNativeAPIGatewayLLMCacheResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindCloudNativeAPIGatewaySecretKey(
            self,
            request: models.BindCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.BindCloudNativeAPIGatewaySecretKeyResponse:
        """
        This API is used to add reference relationships between keys and resources.
        """
        
        kwargs = {}
        kwargs["action"] = "BindCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCloudNativeAPIGatewayAIQuotaConflict(
            self,
            request: models.CheckCloudNativeAPIGatewayAIQuotaConflictRequest,
            opts: Dict = None,
    ) -> models.CheckCloudNativeAPIGatewayAIQuotaConflictResponse:
        """
        This API is used to check whether AI gateway quotas conflict.
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCloudNativeAPIGatewayAIQuotaConflict"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCloudNativeAPIGatewayAIQuotaConflictResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCloudNativeAPIGatewayMCPRouteMatch(
            self,
            request: models.CheckCloudNativeAPIGatewayMCPRouteMatchRequest,
            opts: Dict = None,
    ) -> models.CheckCloudNativeAPIGatewayMCPRouteMatchResponse:
        """
        This API is used to obtain COS-related information before uploading a plugin.
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCloudNativeAPIGatewayMCPRouteMatch"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCloudNativeAPIGatewayMCPRouteMatchResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCloudNativeAPIGatewayMCPToolVersionExist(
            self,
            request: models.CheckCloudNativeAPIGatewayMCPToolVersionExistRequest,
            opts: Dict = None,
    ) -> models.CheckCloudNativeAPIGatewayMCPToolVersionExistResponse:
        """
        This API is used to modify a cloud-native intelligent gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCloudNativeAPIGatewayMCPToolVersionExist"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCloudNativeAPIGatewayMCPToolVersionExistResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CompareCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.CompareCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.CompareCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        This API is used to modify a cloud-native intelligent gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "CompareCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CompareCloudNativeAPIGatewayMCPToolVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAIGWCustomGuardrailPolicy(
            self,
            request: models.CreateAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.CreateAIGWCustomGuardrailPolicyResponse:
        """
        This API is used to create a custom security service policy. It supports direction-based review, external authentication, review windows, and priorities. Starting from version 3.9.9, a maximum of 50 policies can be bound to each capability of each resource in total. PII is counted separately for logs and forwarding. Repeated binding of the same resource and policy does not occupy additional quota. If the limit is exceeded, LimitExceeded.LimitExceeded is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAIGWLLMAutoRouteRecommendation(
            self,
            request: models.CreateAIGWLLMAutoRouteRecommendationRequest,
            opts: Dict = None,
    ) -> models.CreateAIGWLLMAutoRouteRecommendationResponse:
        """
        This API is used to create an AUTO route recommendation for a specified gateway instance.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAIGWLLMAutoRouteRecommendation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAIGWLLMAutoRouteRecommendationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAIGWMAG(
            self,
            request: models.CreateAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.CreateAIGWMAGResponse:
        """
        This API is used to create an AI gateway model access group.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAIGWMAGResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayAIQuota(
            self,
            request: models.CreateCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayAIQuotaResponse:
        """
        This API is used to create AI gateway quotas.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayAIServiceSource(
            self,
            request: models.CreateCloudNativeAPIGatewayAIServiceSourceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayAIServiceSourceResponse:
        """
        This API is used to create an AI service source for a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayAIServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayAIServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayConsumer(
            self,
            request: models.CreateCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayConsumerResponse:
        """
        This API is used to create an AI gateway consumer.
        [Consumer API Key Validity v1.0.7] When SecretBindType=AutoGenerate, AutoSecretKey supports an optional Validity, and the validity rules are the same as those for single creation. For Explicit Existing/None, AutoSecretKey is not allowed. If SecretBindType is omitted, the legacy binding inference is used, and AutoSecretKey is not processed. The returned ID is the consumer ID, not the key ID.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.CreateCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayConsumerGroupResponse:
        """
        This API is used to create an AI gateway consumer group.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        This API is used to create an LLM model API. AUTO intelligent routing can enable intelligent compression through ModelServiceRoute.AutoRouteConfig.CompressionEnabled, which requires the Chat scenario, gateway version 3.9.9 or later, and context compression capability. CompressionStatus and CompressionError are read-only query fields and are ignored when submitted. Sensitive information routing can reference enabled content security policies that cover this model API through SensitiveWordRoute.PolicyIds.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayLLMModelPrice(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelPriceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelPriceResponse:
        """
        This API is used to create AI gateway model unit price configurations.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelPriceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        This API is used to create an LLM model service in a specified gateway instance. The Name must be unique within the same gateway. You can choose whether to disable upstream compression negotiation for providers that explicitly request gzip.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayMCPRoute(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPRouteRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPRouteResponse:
        """
        This API is used to obtain COS-related information before uploading a plugin.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayMCPServer(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPServerResponse:
        """
        This API is used to create an AI Gateway MCP Server.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayMCPTool(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPToolResponse:
        """
        This API is used to create an AI Gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewaySecretKey(
            self,
            request: models.CreateCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewaySecretKeyResponse:
        """
        This API is used to create a consumer key.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateOrModifyCloudNativeAPIGatewayIPRestriction(
            self,
            request: models.CreateOrModifyCloudNativeAPIGatewayIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.CreateOrModifyCloudNativeAPIGatewayIPRestrictionResponse:
        """
        This API is used to create or modify the access control of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateOrModifyCloudNativeAPIGatewayIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateOrModifyCloudNativeAPIGatewayIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAIGWCustomGuardrailPolicy(
            self,
            request: models.DeleteAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWCustomGuardrailPolicyResponse:
        """
        This API is used to first clean up the Route plugin projection of the policy, and then delete the policy and its bindings. If the cleanup fails, Result.Success=false is returned, and the policy is retained for retry after troubleshooting. The bound model, MCP, Agent, or audit engine service is not deleted. The gateway must meet the minimum version 3.9.6, and cngw-ai-custom-guardrail must be installed, enabled, and loaded. Creation, modification, and deletion require the gateway to be in a stable Running state. Policies cannot be modified during upgrade, rollback, or upgrade cancellation.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAIGWLLMCustomModel(
            self,
            request: models.DeleteAIGWLLMCustomModelRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWLLMCustomModelResponse:
        """
        This API is used to delete a custom model under a specified gateway instance.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWLLMCustomModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWLLMCustomModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAIGWMAG(
            self,
            request: models.DeleteAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWMAGResponse:
        """
        This API is used to delete an AI gateway model access group.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWMAGResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayAIQuota(
            self,
            request: models.DeleteCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayAIQuotaResponse:
        """
        This API is used to delete AI gateway quotas.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayAIServiceSource(
            self,
            request: models.DeleteCloudNativeAPIGatewayAIServiceSourceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayAIServiceSourceResponse:
        """
        This API is used to delete the AI service source of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayAIServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayAIServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayConsumer(
            self,
            request: models.DeleteCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayConsumerResponse:
        """
        This API is used to delete an AI gateway consumer. If the consumer is bound to a consumer group/key, unbind it first.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.DeleteCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayConsumerGroupResponse:
        """
        This API is used to delete an AI gateway consumer group.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayIPRestriction(
            self,
            request: models.DeleteCloudNativeAPIGatewayIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayIPRestrictionResponse:
        """
        This API is used to delete the access control of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMCache(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMCacheRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMCacheResponse:
        """
        This API is used to delete a model API cache policy.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMCache"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMCacheResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        This API is used to delete an LLM model API.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMModelPrice(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelPriceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelPriceResponse:
        """
        This API is used to delete the unit price configuration of an AI Gateway LLM model.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelPriceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        This API is used to delete an LLM model service. If the service is bound to a model API, you must unbind it first.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPRoute(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPRouteRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPRouteResponse:
        """
        This API is used to obtain COS-related information before uploading a plugin.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPServer(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPServerResponse:
        """
        This API is used to delete an AI Gateway MCP service.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPTool(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPToolResponse:
        """
        This API is used to delete an AI Gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        This API is used to modify a cloud-native intelligent gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPToolVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewaySecretKey(
            self,
            request: models.DeleteCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewaySecretKeyResponse:
        """
        This API is used to delete a consumer key. If the key is bound, unbind it first.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWConsumerGroupAIQuotaAllocation(
            self,
            request: models.DescribeAIGWConsumerGroupAIQuotaAllocationRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWConsumerGroupAIQuotaAllocationResponse:
        """
        This API is used to query the configuration reference when creating or modifying a consumer group quota. It returns AllocatedQuota and optional SuggestedQuotaLimit by the same quota type and period, without reading actual usage, reserving quota, or blocking saving. If there is no valid quota ancestor, SuggestedQuotaLimit is omitted, indicating no upper-level quota constraint. The gateway must be version 3.9.8 or later, and the target group must be active and not the system ungrouped node.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWConsumerGroupAIQuotaAllocation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWConsumerGroupAIQuotaAllocationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWConsumerGroupAIQuotaList(
            self,
            request: models.DescribeAIGWConsumerGroupAIQuotaListRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWConsumerGroupAIQuotaListResponse:
        """
        This API is used to query actual quota rules, usage, and alarms based on the relationship between the current group and its ancestors or descendant groups and direct members. It returns both enabled and disabled rules, does not fill zero for resources without rules, and does not return DefaultPolicy. Filtering is performed before pagination, and alarm statistics cover the full relationship scope. For both custom and synced organizations, the scope is determined by all parent edges and all member affiliations, without filtering by IsPrimary, and duplicate resources are deduplicated. The gateway version must be 3.9.8 or later, and rules can be read for invalid groups.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWConsumerGroupAIQuotaList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWConsumerGroupAIQuotaListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailBindableResources(
            self,
            request: models.DescribeAIGWCustomGuardrailBindableResourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailBindableResourcesResponse:
        """
        This API is used to paginate query binding candidates and Route occupancy by a business resource type. When editing a policy, pass PolicyId to exclude its own occupancy. When selecting, check both Supported and Occupied. Currently blocked Dify/Custom Agent and Legacy SSE MCP do not enter the bindable list. Use ResourceId instead of RouteIds when creating a policy.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailBindableResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailBindableResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailCapabilities(
            self,
            request: models.DescribeAIGWCustomGuardrailCapabilitiesRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailCapabilitiesResponse:
        """
        This API is used to query the protocol categories, business resource types, review directions, and limits supported by the current control plane. It validates the gateway version and plugin availability. Limits describe capabilities and are neither fields configurable when creating/modifying policies, nor the real-time status of individual data plane instances.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailCapabilities"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailCapabilitiesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailHits(
            self,
            request: models.DescribeAIGWCustomGuardrailHitsRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailHitsResponse:
        """
        This API is used to query audit records by pagination from the CLS topic corresponding to the gateway RuntimeEventLog. Log delivery must be enabled before calling this API. Records are returned in reverse chronological order. The query time input parameter is in Unix seconds, and the record Timestamp is in Unix milliseconds. Multiple audit records may exist for the same streaming service request. This query does not have the 1000-record truncation limit of the export API. Use Offset/Limit for pagination.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailHits"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailHitsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailPolicy(
            self,
            request: models.DescribeAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailPolicyResponse:
        """
        This API is used to query existing policies, desensitized authentication configurations, resource bindings, and configuration synchronization status. Result itself is the policy object, not Result.Policy. The secret key is not returned in plaintext. Omit ApiKey when editing to keep it unchanged.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailPolicyList(
            self,
            request: models.DescribeAIGWCustomGuardrailPolicyListRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailPolicyListResponse:
        """
        This API is used to query policies by gateway with pagination. Limit is required and ranges from 1 to 100. Offset defaults to 0. Search by name/description and filter by configuration are supported. Multiple values within the same filter item are evaluated with OR, while different filter items are evaluated with AND. Result.DataList is the policy array.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailPolicyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailPolicyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWLLMModelAPIIPRestriction(
            self,
            request: models.DescribeAIGWLLMModelAPIIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWLLMModelAPIIPRestrictionResponse:
        """
        This API is used to query the IP allowlist or blocklist configuration of a specified model API. If configured, it returns the enablement status, list type, and address list.

        In control plane versions that support empty list responses, if no IP allowlist or blocklist is configured or the gateway does not support this capability, Enable=false and AddressList=[] are returned, and RestrictionType is omitted.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWLLMModelAPIIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWLLMModelAPIIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWLLMModelBillingCatalogs(
            self,
            request: models.DescribeAIGWLLMModelBillingCatalogsRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWLLMModelBillingCatalogsResponse:
        """
        This API is used to query the billing catalog of enabled multimodal models compatible with the current engine, for selecting models, pricing units, and fixed billing items.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWLLMModelBillingCatalogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWLLMModelBillingCatalogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWMAG(
            self,
            request: models.DescribeAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWMAGResponse:
        """
        This API is used to query the details of a model access group.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWMAGResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWMAGList(
            self,
            request: models.DescribeAIGWMAGListRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWMAGListResponse:
        """
        This API is used to query the list of model access groups.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWMAGList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWMAGListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCNGWServicesWithRoutes(
            self,
            request: models.DescribeCNGWServicesWithRoutesRequest,
            opts: Dict = None,
    ) -> models.DescribeCNGWServicesWithRoutesResponse:
        """
        This API is used to query the service and route list of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCNGWServicesWithRoutes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCNGWServicesWithRoutesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayAIQuota(
            self,
            request: models.DescribeCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayAIQuotaResponse:
        """
        This API is used to query AI gateway quotas.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayAIQuotaList(
            self,
            request: models.DescribeCloudNativeAPIGatewayAIQuotaListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayAIQuotaListResponse:
        """
        This API is used to query the AI quota configuration list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayAIQuotaList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayAIQuotaListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayAIServiceSourceList(
            self,
            request: models.DescribeCloudNativeAPIGatewayAIServiceSourceListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayAIServiceSourceListResponse:
        """
        This API is used to query the AI service source of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayAIServiceSourceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayAIServiceSourceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConsumer(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerResponse:
        """
        This API is used to query the details of a cloud-native consumer.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerGroupResponse:
        """
        This API is used to query the details of a consumer group.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayIPRestriction(
            self,
            request: models.DescribeCloudNativeAPIGatewayIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayIPRestrictionResponse:
        """
        This API is used to query the access control of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMCache(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMCacheRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMCacheResponse:
        """
        This API is used to query the cache policy of a model API.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMCache"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMCacheResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMCacheList(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMCacheListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMCacheListResponse:
        """
        This API is used to query the model API cache policy list by page.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMCacheList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMCacheListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMCacheOverview(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMCacheOverviewRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMCacheOverviewResponse:
        """
        This API is used to query the summary of cache policy configurations for model APIs.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMCacheOverview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMCacheOverviewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        This API is used to query the details of a single LLM model API.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelAPIs(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelAPIsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelAPIsResponse:
        """
        This API is used to query the list of all LLM model APIs under a specified gateway instance. It supports fuzzy search by name keyword, filtering by filter, and paginated queries. For binding scenarios, you can filter the model APIs that can be bound by using the ConsumerGroupId and UseToBind parameters.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelAPIs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelAPIsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelPriceList(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelPriceListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelPriceListResponse:
        """
        This API is used to query the unit price list of AI Gateway LLM models.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelPriceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelPriceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        This API is used to query the details of a single LLM ModelService.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelServices(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelServicesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelServicesResponse:
        """
        This API is used to query the list of LLM ModelServices.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMTokenUsageList(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMTokenUsageListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMTokenUsageListResponse:
        """
        This API is used to query AI gateway Token consumption statistics (consumer spending data).
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMTokenUsageList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMTokenUsageListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMTokenUsageStatistics(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMTokenUsageStatisticsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMTokenUsageStatisticsResponse:
        """
        This API is used to query AI gateway Token consumption statistics, including consumer spending data.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMTokenUsageStatistics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMTokenUsageStatisticsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPRouteList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPRouteListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPRouteListResponse:
        """
        This API is used to obtain COS-related information before uploading a plugin.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPRouteList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPRouteListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServer(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerResponse:
        """
        This API is used to query AI Gateway MCP service information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServerACL(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerACLRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerACLResponse:
        """
        This API is used to view the MCP Server ACL.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServerACL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerACLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServerAuth(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerAuthRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerAuthResponse:
        """
        This API is used to query the authentication configuration of the MCP Server.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServerAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServerList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerListResponse:
        """
        This API is used to query the MCP service list in AI Gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServerList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPTool(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolResponse:
        """
        This API is used to view an AI Gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolACLList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolACLListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolACLListResponse:
        """
        This API is used to query the ACL status overview of all tools under a cloud-native gateway MCP Server (including the Server ACLType echo).
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolACLList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolACLListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolImportTask(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolImportTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolImportTaskResponse:
        """
        This API is used to query the progress of a batch import task for MCP Tools.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolImportTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolImportTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolListResponse:
        """
        This API is used to query the list of AI Gateway MCP Tools.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        This API is used to modify a cloud-native intelligent gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolVersionList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolVersionListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolVersionListResponse:
        """
        This API is used to modify a cloud-native intelligent gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolVersionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolVersionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolsFromFile(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolsFromFileRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolsFromFileResponse:
        """
        This API is used to parse importable MCP tools from an OpenAPI file.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolsFromFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolsFromFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewaySecretKey(
            self,
            request: models.DescribeCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaySecretKeyResponse:
        """
        This API is used to query key details. The SecretValue field is masked.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewaySecretKeyList(
            self,
            request: models.DescribeCloudNativeAPIGatewaySecretKeyListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaySecretKeyListResponse:
        """
        This API is used to query the key list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewaySecretKeyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaySecretKeyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewaySecretKeyValue(
            self,
            request: models.DescribeCloudNativeAPIGatewaySecretKeyValueRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaySecretKeyValueResponse:
        """
        This API is used to query the plaintext value of a key. The plaintext value of a KMS key cannot be obtained.
        [Consumer API Key Validity v1.0.7] The plaintext of a consumer ApiKey can be read only once: in this release, a newly created private System/AutoWithConsumer (including batch System) can be atomically consumed once by an authorized user. Custom, KMS, pre-upgrade existing keys, Public/SourceDeleted replicas, or keys that have already been displayed are rejected. If decryption fails, the Key is not consumed. If the response is lost, the opportunity is not restored. The response is still Result:string. Persistence, logging, and automatic retries are prohibited. Other types follow the original contract.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewaySecretKeyValue"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaySecretKeyValueResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportAIGWCustomGuardrailHits(
            self,
            request: models.ExportAIGWCustomGuardrailHitsRequest,
            opts: Dict = None,
    ) -> models.ExportAIGWCustomGuardrailHitsResponse:
        """
        This API is used to synchronously export audit records from the CLS topic corresponding to RuntimeEventLog. Log delivery must be enabled first. A single export can return up to 1000 records. You can choose csv (default) or json. Result.Content is the Base64-encoded file content, not a download link. When Truncated=true, more records may exist. Narrow the time range and export them separately.

        This product is cngw, and its version is 2023-04-18. Configure common parameters and signatures according to TencentCloud API specifications. In API Explorer, select the target environment. The sample request body contains only business parameters, and the Chinese diagnostic sample assumes the common parameter Language=zh-CN. All business fields in the response are located in Response.Result, and Response.RequestId is the TencentCloud API request ID. An HTTP success does not mean Result.Success=true. The sample IDs, domain names, and authentication values are placeholders and must be replaced with actual values.
        """
        
        kwargs = {}
        kwargs["action"] = "ExportAIGWCustomGuardrailHits"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportAIGWCustomGuardrailHitsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAIGWCustomGuardrailPolicy(
            self,
            request: models.ModifyAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.ModifyAIGWCustomGuardrailPolicyResponse:
        """
        This API is used to modify a custom security service policy. It supports direction-based review, external authentication, review windows, and priorities. Starting from version 3.9.9, a maximum of 50 policies can be bound to each capability of each resource in total. PII is counted separately for logs and forwarding. Repeated binding of the same resource and policy does not occupy additional quota. If the limit is exceeded, LimitExceeded.LimitExceeded is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAIGWLLMModelAPIIPRestriction(
            self,
            request: models.ModifyAIGWLLMModelAPIIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.ModifyAIGWLLMModelAPIIPRestrictionResponse:
        """
        This API is used to enable, update, or disable an IP allowlist or blocklist for a specified model API. When enabling, you must provide the list type and IP address list. Each request overwrites the original configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAIGWLLMModelAPIIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAIGWLLMModelAPIIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAIGWMAG(
            self,
            request: models.ModifyAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.ModifyAIGWMAGResponse:
        """
        This API is used to modify an AI gateway model access group.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAIGWMAGResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayAIQuota(
            self,
            request: models.ModifyCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayAIQuotaResponse:
        """
        This API is used to modify AI gateway quotas.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayAIServiceSource(
            self,
            request: models.ModifyCloudNativeAPIGatewayAIServiceSourceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayAIServiceSourceResponse:
        """
        This API is used to modify the AI service source of a cloud-native gateway.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayAIServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayAIServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayConsumer(
            self,
            request: models.ModifyCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayConsumerResponse:
        """
        This API is used to modify an AI gateway consumer.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.ModifyCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayConsumerGroupResponse:
        """
        This API is used to modify a consumer group.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        This API is used to modify an LLM model API. AUTO intelligent routing can enable intelligent compression through ModelServiceRoute.AutoRouteConfig.CompressionEnabled, which requires the Chat scenario, gateway version 3.9.9 or later, and context compression capability. CompressionStatus and CompressionError are read-only query fields and are ignored when submitted. Sensitive information routing can reference enabled content security policies that cover this model API through SensitiveWordRoute.PolicyIds.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMModelPrice(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelPriceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelPriceResponse:
        """
        This API is used to modify the unit price configuration of an LLM model.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelPriceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        This API is used to modify an LLM ModelService.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPRoute(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPRouteRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPRouteResponse:
        """
        This API is used to obtain COS-related information before uploading a plugin.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPRouteStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPRouteStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPRouteStatusResponse:
        """
        This API is used to obtain COS-related information before uploading a plugin.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPRouteStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPRouteStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServer(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerResponse:
        """
        This API is used to modify the MCP service configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServerACL(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerACLRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerACLResponse:
        """
        This API is used to modify the MCP Server ACL.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServerACL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerACLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServerAuth(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerAuthRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerAuthResponse:
        """
        This API is used to modify the authentication configuration of an MCP Server.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServerAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServerStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerStatusResponse:
        """
        This API is used to create an AI Gateway MCP Server.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServerStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPTool(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolResponse:
        """
        This API is used to modify an AI Gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPToolACL(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolACLRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolACLResponse:
        """
        This API is used to modify the MCP Server Tool ACL.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPToolACL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolACLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPToolStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolStatusResponse:
        """
        This API is used to modify the online/offline status of an AI Gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPToolStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewaySecretKey(
            self,
            request: models.ModifyCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewaySecretKeyResponse:
        """
        This API is used to modify an AI gateway key.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveCloudNativeAPIGatewayConsumerGroupAuth(
            self,
            request: models.RemoveCloudNativeAPIGatewayConsumerGroupAuthRequest,
            opts: Dict = None,
    ) -> models.RemoveCloudNativeAPIGatewayConsumerGroupAuthResponse:
        """
        This API is used to remove a consumer group authorization from a resource (model API / MCP Server).
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveCloudNativeAPIGatewayConsumerGroupAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveCloudNativeAPIGatewayConsumerGroupAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveCloudNativeAPIGatewayConsumerInGroup(
            self,
            request: models.RemoveCloudNativeAPIGatewayConsumerInGroupRequest,
            opts: Dict = None,
    ) -> models.RemoveCloudNativeAPIGatewayConsumerInGroupResponse:
        """
        This API is used to remove a consumer from a consumer group.
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveCloudNativeAPIGatewayConsumerInGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveCloudNativeAPIGatewayConsumerInGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RollbackCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.RollbackCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.RollbackCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        This API is used to modify a cloud-native intelligent gateway MCP Tool.
        """
        
        kwargs = {}
        kwargs["action"] = "RollbackCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RollbackCloudNativeAPIGatewayMCPToolVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindCloudNativeAPIGatewaySecretKey(
            self,
            request: models.UnbindCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.UnbindCloudNativeAPIGatewaySecretKeyResponse:
        """
        This API is used to unbind a key.
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateCloudNativeAPIGatewayMCPTools(
            self,
            request: models.UpdateCloudNativeAPIGatewayMCPToolsRequest,
            opts: Dict = None,
    ) -> models.UpdateCloudNativeAPIGatewayMCPToolsResponse:
        """
        This API is used to import MCP Tools parsed from OpenAPI files in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateCloudNativeAPIGatewayMCPTools"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateCloudNativeAPIGatewayMCPToolsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)