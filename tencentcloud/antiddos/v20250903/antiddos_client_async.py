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
from tencentcloud.antiddos.v20250903 import models
from typing import Dict


class AntiddosClient(AbstractClient):
    _apiVersion = '2025-09-03'
    _endpoint = 'antiddos.intl.tencentcloudapi.com'
    _service = 'antiddos'

    async def CreateProtection(
            self,
            request: models.CreateProtectionRequest,
            opts: Dict = None,
    ) -> models.CreateProtectionResponse:
        """
        <p>This API is used to create a DDoS Defender protection instance.</p><p>A protection instance is the basic unit that carries protection policies and protected resources in DDoS Defender. After creation, you can configure protection policies in the instance and bind cloud resources that need protection.</p><p><strong>Prerequisites:</strong> The current Tencent Cloud root account has subscribed to a DDoS Defender plan. For details, see <a href="https://www.tencentcloud.com/document/product/297/137989?from_cn_redirect=1">Purchase Guide</a>.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProtection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProtectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProtection(
            self,
            request: models.DeleteProtectionRequest,
            opts: Dict = None,
    ) -> models.DeleteProtectionResponse:
        """
        <p>This API is used to delete a protection instance.</p>
        <p>After deletion, the protection instance and its bound protection policies will no longer take effect. Ensure that no protected resources are in use in the protection instance, or rebind the protected resources to another protection instance in advance.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProtection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProtectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDDoSBlockRecords(
            self,
            request: models.DescribeDDoSBlockRecordsRequest,
            opts: Dict = None,
    ) -> models.DescribeDDoSBlockRecordsResponse:
        """
        Query block unblock records and unblocking quota info.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDDoSBlockRecords"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDDoSBlockRecordsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDDoSProtectionPolicy(
            self,
            request: models.DescribeDDoSProtectionPolicyRequest,
            opts: Dict = None,
    ) -> models.DescribeDDoSProtectionPolicyResponse:
        """
        <p>This API is used to query the details of L3/4 DDoS protection policies under a protection instance by instance ID.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDDoSProtectionPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDDoSProtectionPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProtectionResources(
            self,
            request: models.DescribeProtectionResourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeProtectionResourcesResponse:
        """
        <p>This API is used to query the protected resources bound to a protection instance by the protection instance ID. Pagination and filtering by resource type are supported.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProtectionResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProtectionResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProtections(
            self,
            request: models.DescribeProtectionsRequest,
            opts: Dict = None,
    ) -> models.DescribeProtectionsResponse:
        """
        <p>This API is used to query the DDoS Defender protection instances that the current account has permission to access by filter conditions, with pagination supported.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProtections"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProtectionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourceProtections(
            self,
            request: models.DescribeResourceProtectionsRequest,
            opts: Dict = None,
    ) -> models.DescribeResourceProtectionsResponse:
        """
        <p>This API is used to query the DDoS Defender protection instance currently bound to a cloud resource by the six-segment resource format.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourceProtections"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourceProtectionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDDoSProtectionPolicy(
            self,
            request: models.ModifyDDoSProtectionPolicyRequest,
            opts: Dict = None,
    ) -> models.ModifyDDoSProtectionPolicyResponse:
        """
        <p>This API is used to modify the L3/4 DDoS protection policy of a protection instance by the protection instance ID.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDDoSProtectionPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDDoSProtectionPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProtection(
            self,
            request: models.ModifyProtectionRequest,
            opts: Dict = None,
    ) -> models.ModifyProtectionResponse:
        """
        This API is used to modify a protection instance. You can modify the name of the protection instance.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProtection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProtectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProtectionResource(
            self,
            request: models.ModifyProtectionResourceRequest,
            opts: Dict = None,
    ) -> models.ModifyProtectionResourceResponse:
        """
        <p>This API is used to modify the protected resources of a protection instance.</p><p>This API is used to add, replace, or remove protected resources (that is, cloud resources bound to the instance for protection) in a protection instance.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProtectionResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProtectionResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnblockResources(
            self,
            request: models.UnblockResourcesRequest,
            opts: Dict = None,
    ) -> models.UnblockResourcesResponse:
        """
        Apply for unblocking resources. You can obtain the unblocking status of resources through the DescribeDDoSBlockRecords API.
        """
        
        kwargs = {}
        kwargs["action"] = "UnblockResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnblockResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)