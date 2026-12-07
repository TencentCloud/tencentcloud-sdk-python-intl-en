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
from tencentcloud.vod.v20240718 import models
from typing import Dict


class VodClient(AbstractClient):
    _apiVersion = '2024-07-18'
    _endpoint = 'vod.intl.tencentcloudapi.com'
    _service = 'vod'

    async def CreateIncrementalMigrationStrategy(
            self,
            request: models.CreateIncrementalMigrationStrategyRequest,
            opts: Dict = None,
    ) -> models.CreateIncrementalMigrationStrategyResponse:
        """
        Create an incremental migration policy.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateIncrementalMigrationStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateIncrementalMigrationStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateStorage(
            self,
            request: models.CreateStorageRequest,
            opts: Dict = None,
    ) -> models.CreateStorageResponse:
        """
        This API is used to create a bucket for professional edition applications.

        Note:
        -This interface is only used for professional applications.
        -When a customer creates a professional edition application for video-on-demand (VOD), the system default enables storage in partial regions for customers. If users need to enable storage in other regions, they can use this API.
        -You can query ALL storage regions and regions of the storage bucket that have already been enabled via the [DescribeStorageRegions](https://www.tencentcloud.com/document/product/266/72480?from_cn_redirect=1) API.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateStorage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateStorageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateStorageCredentials(
            self,
            request: models.CreateStorageCredentialsRequest,
            opts: Dict = None,
    ) -> models.CreateStorageCredentialsResponse:
        """
        This API is used to generate temporary access credentials for professional applications based on specified policies, such as temporary credentials for client upload.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateStorageCredentials"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateStorageCredentialsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteIncrementalMigrationStrategy(
            self,
            request: models.DeleteIncrementalMigrationStrategyRequest,
            opts: Dict = None,
    ) -> models.DeleteIncrementalMigrationStrategyResponse:
        """
        Delete an incremental migration policy.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteIncrementalMigrationStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteIncrementalMigrationStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeIncrementalMigrationStrategyInfos(
            self,
            request: models.DescribeIncrementalMigrationStrategyInfosRequest,
            opts: Dict = None,
    ) -> models.DescribeIncrementalMigrationStrategyInfosResponse:
        """
        Query incremental migration policy information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeIncrementalMigrationStrategyInfos"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeIncrementalMigrationStrategyInfosResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeStorage(
            self,
            request: models.DescribeStorageRequest,
            opts: Dict = None,
    ) -> models.DescribeStorageResponse:
        """
        This API is used to query bucket info in the professional application and simultaneously support paging query.

        Note:
        -This interface is only used for professional applications.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeStorage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeStorageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyIncrementalMigrationStrategy(
            self,
            request: models.ModifyIncrementalMigrationStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyIncrementalMigrationStrategyResponse:
        """
        Create an incremental migration policy.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyIncrementalMigrationStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyIncrementalMigrationStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)