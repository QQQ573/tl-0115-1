<template>
  <div class="page-container">
    <div class="page-header">
      <h2>报名记录</h2>
      <el-button type="primary" @click="handleAdd">
        <el-icon><Plus /></el-icon>
        新增报名
      </el-button>
    </div>

    <el-card class="search-card">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="营期">
          <el-select v-model="searchForm.camp_id" placeholder="请选择营期" clearable filterable>
            <el-option
              v-for="camp in campList"
              :key="camp.id"
              :label="camp.name"
              :value="camp.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="缴费状态">
          <el-select v-model="searchForm.payment_status" placeholder="请选择状态" clearable>
            <el-option label="未缴费" value="unpaid" />
            <el-option label="已缴费" value="paid" />
            <el-option label="部分缴费" value="partial" />
            <el-option label="已退款" value="refunded" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="handleReset">
            <el-icon><Refresh /></el-icon>
            重置
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card class="table-card">
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column label="学员姓名" width="120">
          <template #default="{ row }">
            {{ row.student?.name || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="营期名称" min-width="180">
          <template #default="{ row }">
            {{ row.camp?.name || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="营种" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.camp" type="primary">{{ row.camp.camp_type }}</el-tag>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="enrollment_date" label="报名日期" width="120" />
        <el-table-column prop="payment_status" label="缴费状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getPaymentTagType(row.payment_status)">
              {{ getPaymentText(row.payment_status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="健康告知" width="100">
          <template #default="{ row }">
            <el-link v-if="row.health_declaration_file" type="primary" :href="row.health_declaration_file" target="_blank">
              查看扫描件
            </el-link>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="notes" label="备注" show-overflow-tooltip />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="success" link @click="handleEdit(row)">编辑</el-button>
            <el-button type="primary" link @click="handleUpload(row)">上传健康告知</el-button>
            <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-pagination
        class="pagination"
        background
        layout="total, sizes, prev, pager, next, jumper"
        :total="total"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="pageSize"
        :current-page="currentPage"
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
      />
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form :model="formData" :rules="formRules" ref="formRef" label-width="120px">
        <el-form-item label="学员" prop="student_id">
          <el-select v-model="formData.student_id" placeholder="请选择学员" style="width: 100%" filterable>
            <el-option
              v-for="student in studentList"
              :key="student.id"
              :label="student.name"
              :value="student.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="营期" prop="camp_id">
          <el-select v-model="formData.camp_id" placeholder="请选择营期" style="width: 100%" filterable>
            <el-option
              v-for="camp in campList"
              :key="camp.id"
              :label="camp.name"
              :value="camp.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="报名日期" prop="enrollment_date">
          <el-date-picker
            v-model="formData.enrollment_date"
            type="date"
            placeholder="选择报名日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="缴费状态" prop="payment_status">
          <el-select v-model="formData.payment_status" placeholder="请选择状态" style="width: 100%">
            <el-option label="未缴费" value="unpaid" />
            <el-option label="已缴费" value="paid" />
            <el-option label="部分缴费" value="partial" />
            <el-option label="已退款" value="refunded" />
          </el-select>
        </el-form-item>
        <el-form-item label="健康告知" prop="health_declaration">
          <el-input
            v-model="formData.health_declaration"
            type="textarea"
            :rows="3"
            placeholder="请输入健康告知内容"
          />
        </el-form-item>
        <el-form-item label="备注" prop="notes">
          <el-input
            v-model="formData.notes"
            type="textarea"
            :rows="2"
            placeholder="请输入备注"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="uploadDialogVisible" title="上传健康告知扫描件" width="500px">
      <el-upload
        drag
        action="#"
        :auto-upload="false"
        :on-change="handleFileChange"
        :limit="1"
        accept=".pdf,.jpg,.jpeg,.png"
      >
        <el-icon class="el-icon--upload"><upload-filled /></el-icon>
        <div class="el-upload__text">
          将文件拖到此处，或<em>点击上传</em>
        </div>
        <template #tip>
          <div class="el-upload__tip">
            支持 PDF、JPG、PNG 格式
          </div>
        </template>
      </el-upload>
      <template #footer>
        <el-button @click="uploadDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleUploadSubmit" :disabled="!uploadFile">
          上传
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { UploadFilled } from '@element-plus/icons-vue'
import {
  getEnrollments,
  createEnrollment,
  updateEnrollment,
  deleteEnrollment,
  uploadHealthDeclaration
} from '../api/enrollments'
import { getStudents } from '../api/students'
import { getCamps } from '../api/camps'

const tableData = ref([])
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const dialogVisible = ref(false)
const uploadDialogVisible = ref(false)
const dialogTitle = ref('')
const formRef = ref(null)
const isEdit = ref(false)
const editId = ref(null)
const uploadFile = ref(null)
const uploadEnrollmentId = ref(null)
const studentList = ref([])
const campList = ref([])

const searchForm = reactive({
  camp_id: null,
  payment_status: ''
})

const formData = reactive({
  student_id: null,
  camp_id: null,
  enrollment_date: '',
  payment_status: 'unpaid',
  health_declaration: '',
  notes: ''
})

const formRules = {
  student_id: [{ required: true, message: '请选择学员', trigger: 'change' }],
  camp_id: [{ required: true, message: '请选择营期', trigger: 'change' }],
  enrollment_date: [{ required: true, message: '请选择报名日期', trigger: 'change' }]
}

const getPaymentText = (status) => {
  const map = {
    unpaid: '未缴费',
    paid: '已缴费',
    partial: '部分缴费',
    refunded: '已退款'
  }
  return map[status] || status
}

const getPaymentTagType = (status) => {
  const map = {
    unpaid: 'info',
    paid: 'success',
    partial: 'warning',
    refunded: 'danger'
  }
  return map[status] || 'info'
}

const fetchStudents = async () => {
  try {
    const res = await getStudents({ page: 1, page_size: 500 })
    studentList.value = res.items
  } catch (error) {
    console.error('获取学员列表失败', error)
    ElMessage.error('获取学员列表失败')
  }
}

const fetchCamps = async () => {
  try {
    const res = await getCamps({ page: 1, page_size: 100 })
    campList.value = res.items
  } catch (error) {
    console.error('获取营期列表失败', error)
    ElMessage.error('获取营期列表失败')
  }
}

const fetchData = async () => {
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value,
      camp_id: searchForm.camp_id || undefined,
      payment_status: searchForm.payment_status || undefined
    }
    const res = await getEnrollments(params)
    tableData.value = res.items
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取报名记录失败')
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchData()
}

const handleReset = () => {
  searchForm.camp_id = null
  searchForm.payment_status = ''
  currentPage.value = 1
  fetchData()
}

const handleSizeChange = (val) => {
  pageSize.value = val
  currentPage.value = 1
  fetchData()
}

const handleCurrentChange = (val) => {
  currentPage.value = val
  fetchData()
}

const handleAdd = () => {
  isEdit.value = false
  dialogTitle.value = '新增报名'
  Object.assign(formData, {
    student_id: null,
    camp_id: null,
    enrollment_date: new Date().toISOString().split('T')[0],
    payment_status: 'unpaid',
    health_declaration: '',
    notes: ''
  })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  editId.value = row.id
  dialogTitle.value = '编辑报名'
  Object.assign(formData, {
    student_id: row.student_id,
    camp_id: row.camp_id,
    enrollment_date: row.enrollment_date,
    payment_status: row.payment_status,
    health_declaration: row.health_declaration,
    notes: row.notes
  })
  dialogVisible.value = true
}

const handleDelete = (row) => {
  ElMessageBox.confirm('确定要删除该报名记录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await deleteEnrollment(row.id)
      ElMessage.success('删除成功')
      fetchData()
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

const handleUpload = (row) => {
  uploadEnrollmentId.value = row.id
  uploadFile.value = null
  uploadDialogVisible.value = true
}

const handleFileChange = (file) => {
  uploadFile.value = file.raw
}

const handleUploadSubmit = async () => {
  if (!uploadFile.value) {
    ElMessage.warning('请选择文件')
    return
  }
  try {
    await uploadHealthDeclaration(uploadEnrollmentId.value, uploadFile.value)
    ElMessage.success('上传成功')
    uploadDialogVisible.value = false
    fetchData()
  } catch (error) {
    ElMessage.error('上传失败')
  }
}

const handleSubmit = async () => {
  try {
    await formRef.value.validate()
  } catch (error) {
    return
  }

  try {
    if (isEdit.value) {
      await updateEnrollment(editId.value, formData)
      ElMessage.success('更新成功')
    } else {
      await createEnrollment(formData)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    fetchData()
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '操作失败')
  }
}

onMounted(() => {
  fetchData()
  fetchStudents()
  fetchCamps()
})
</script>

<style scoped>
.page-container {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.page-header h2 {
  margin: 0;
  color: #303133;
}

.search-card,
.table-card {
  border-radius: 8px;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>
