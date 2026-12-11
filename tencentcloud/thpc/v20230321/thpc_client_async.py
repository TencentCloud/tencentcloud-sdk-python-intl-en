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
from tencentcloud.thpc.v20230321 import models
from typing import Dict


class ThpcClient(AbstractClient):
    _apiVersion = '2023-03-21'
    _endpoint = 'thpc.intl.tencentcloudapi.com'
    _service = 'thpc'

    async def CreateWorkspaces(
            self,
            request: models.CreateWorkspacesRequest,
            opts: Dict = None,
    ) -> models.CreateWorkspacesResponse:
        """
        This API is used to create workspaces.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWorkspaces(
            self,
            request: models.DescribeWorkspacesRequest,
            opts: Dict = None,
    ) -> models.DescribeWorkspacesResponse:
        """
        This API is used to query the workspace list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def InquirePriceModifyWorkspacesChargeType(
            self,
            request: models.InquirePriceModifyWorkspacesChargeTypeRequest,
            opts: Dict = None,
    ) -> models.InquirePriceModifyWorkspacesChargeTypeResponse:
        """
        This API is used to query the price of converting pay-as-you-go workspaces to monthly subscription. It does not create orders or change resources.
        """
        
        kwargs = {}
        kwargs["action"] = "InquirePriceModifyWorkspacesChargeType"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.InquirePriceModifyWorkspacesChargeTypeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyWorkspacesAttribute(
            self,
            request: models.ModifyWorkspacesAttributeRequest,
            opts: Dict = None,
    ) -> models.ModifyWorkspacesAttributeResponse:
        """
        This API is used to modify workspace attributes. Currently, only the workspace name can be modified.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyWorkspacesAttribute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyWorkspacesAttributeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyWorkspacesChargeType(
            self,
            request: models.ModifyWorkspacesChargeTypeRequest,
            opts: Dict = None,
    ) -> models.ModifyWorkspacesChargeTypeResponse:
        """
        This API is used to submit an order for converting a pay-as-you-go workspace to monthly subscription. Only workspaces in the ONLINE state with the POSTPAID_BY_HOUR billing mode are supported.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyWorkspacesChargeType"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyWorkspacesChargeTypeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyWorkspacesRenewFlag(
            self,
            request: models.ModifyWorkspacesRenewFlagRequest,
            opts: Dict = None,
    ) -> models.ModifyWorkspacesRenewFlagResponse:
        """
        This API is used to modify the attributes of a workspace. Currently, only the name of a workspace can be modified.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyWorkspacesRenewFlag"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyWorkspacesRenewFlagResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TerminateWorkspaces(
            self,
            request: models.TerminateWorkspacesRequest,
            opts: Dict = None,
    ) -> models.TerminateWorkspacesResponse:
        """
        This API is used to actively return workspaces.
        """
        
        kwargs = {}
        kwargs["action"] = "TerminateWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TerminateWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)