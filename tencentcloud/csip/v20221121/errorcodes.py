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


# CAM signature/authentication error.
AUTHFAILURE = 'AuthFailure'

# DryRun operation means the request will be successful, but the DryRun parameter is passed.
DRYRUNOPERATION = 'DryRunOperation'

# Operation failed.
FAILEDOPERATION = 'FailedOperation'

# FailedOperation.APIServerFail
FAILEDOPERATION_APISERVERFAIL = 'FailedOperation.APIServerFail'

# FailedOperation.DasbAmountNotEnough
FAILEDOPERATION_DASBAMOUNTNOTENOUGH = 'FailedOperation.DasbAmountNotEnough'

# FailedOperation.DasbErrorCode
FAILEDOPERATION_DASBERRORCODE = 'FailedOperation.DasbErrorCode'

# FailedOperation.DasbInvalidSecretId
FAILEDOPERATION_DASBINVALIDSECRETID = 'FailedOperation.DasbInvalidSecretId'

# FailedOperation.DasbInvalidSecretKey
FAILEDOPERATION_DASBINVALIDSECRETKEY = 'FailedOperation.DasbInvalidSecretKey'

# FailedOperation.Export
FAILEDOPERATION_EXPORT = 'FailedOperation.Export'

# Internal error.
INTERNALERROR = 'InternalError'

# Invalid filter
INVALIDFILTER = 'InvalidFilter'

# Parameter error.
INVALIDPARAMETER = 'InvalidParameter'

# InvalidParameter.DateRange
INVALIDPARAMETER_DATERANGE = 'InvalidParameter.DateRange'

# Decrypt error
INVALIDPARAMETER_DECRYPTERROR = 'InvalidParameter.DecryptError'

# InvalidParameter.DuplicateParameters
INVALIDPARAMETER_DUPLICATEPARAMETERS = 'InvalidParameter.DuplicateParameters'

# InvalidParameter.IllegalRequest
INVALIDPARAMETER_ILLEGALREQUEST = 'InvalidParameter.IllegalRequest'

# InvalidParameter.InstanceNotExist
INVALIDPARAMETER_INSTANCENOTEXIST = 'InvalidParameter.InstanceNotExist'

# InvalidParameter.InvalidFormat
INVALIDPARAMETER_INVALIDFORMAT = 'InvalidParameter.InvalidFormat'

# InvalidParameter.MissingParameter
INVALIDPARAMETER_MISSINGPARAMETER = 'InvalidParameter.MissingParameter'

# InvalidParameter.ParsingError
INVALIDPARAMETER_PARSINGERROR = 'InvalidParameter.ParsingError'

# InvalidParameter.RegexRuleError
INVALIDPARAMETER_REGEXRULEERROR = 'InvalidParameter.RegexRuleError'

# InvalidParameter.ResourceId
INVALIDPARAMETER_RESOURCEID = 'InvalidParameter.ResourceId'

# InvalidParameter.ResourceIdError
INVALIDPARAMETER_RESOURCEIDERROR = 'InvalidParameter.ResourceIdError'

# InvalidParameter.ReverShellKeyFieldAllEmpty
INVALIDPARAMETER_REVERSHELLKEYFIELDALLEMPTY = 'InvalidParameter.ReverShellKeyFieldAllEmpty'

# InvalidParameter.RuleHostDuplicateErr
INVALIDPARAMETER_RULEHOSTDUPLICATEERR = 'InvalidParameter.RuleHostDuplicateErr'

# InvalidParameter.RuleHostipErr
INVALIDPARAMETER_RULEHOSTIPERR = 'InvalidParameter.RuleHostipErr'

# InvalidParameter.TopicNotExist
INVALIDPARAMETER_TOPICNOTEXIST = 'InvalidParameter.TopicNotExist'

# Invalid parameter combination.
INVALIDPARAMETERCOMBINATION = 'InvalidParameterCombination'

# Parameter value error.
INVALIDPARAMETERVALUE = 'InvalidParameterValue'

# SQL query failed.
INVALIDPARAMETERVALUE_SQLQUERYFAILED = 'InvalidParameterValue.SQLQueryFailed'

# The quota limit is exceeded.
LIMITEXCEEDED = 'LimitExceeded'

# LimitExceeded.AreaQuota
LIMITEXCEEDED_AREAQUOTA = 'LimitExceeded.AreaQuota'

# Missing parameter error.
MISSINGPARAMETER = 'MissingParameter'

# Operation denied.
OPERATIONDENIED = 'OperationDenied'

# Region error.
REGIONERROR = 'RegionError'

# The number of requests exceeds the frequency limit.
REQUESTLIMITEXCEEDED = 'RequestLimitExceeded'

# The resource is occupied.
RESOURCEINUSE = 'ResourceInUse'

# Insufficient resources.
RESOURCEINSUFFICIENT = 'ResourceInsufficient'

# Insufficient log analysis volume.
RESOURCEINSUFFICIENT_LOGANALYSISQUANTITYINSUFFICIENT = 'ResourceInsufficient.LogAnalysisQuantityInsufficient'

# Resources do not exist.
RESOURCENOTFOUND = 'ResourceNotFound'

# The resource is unavailable.
RESOURCEUNAVAILABLE = 'ResourceUnavailable'

# Resources have been sold out.
RESOURCESSOLDOUT = 'ResourcesSoldOut'

# Unauthorized operation.
UNAUTHORIZEDOPERATION = 'UnauthorizedOperation'

# Unauthorized operation. The CloudAudit service is not authorized.
UNAUTHORIZEDOPERATION_CLOUDAUDIT = 'UnauthorizedOperation.CloudAudit'

# Unauthorized operation. The COS service is not authorized.
UNAUTHORIZEDOPERATION_COS = 'UnauthorizedOperation.Cos'

# UnauthorizedOperation.NoPermission
UNAUTHORIZEDOPERATION_NOPERMISSION = 'UnauthorizedOperation.NoPermission'

# Unknown parameter error.
UNKNOWNPARAMETER = 'UnknownParameter'

# The operation is not supported.
UNSUPPORTEDOPERATION = 'UnsupportedOperation'
