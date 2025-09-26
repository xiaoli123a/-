pipeline {
    agent any // 指定流水线在任何可用代理上运行

    environment {
        // 定义虚拟环境目录名
        VENV_DIR = '.venv'
    }

    stages {
        stage('Checkout') {
            steps {
                echo '从版本库拉取源代码...'
                // 从配置的SCM（如Git）拉取代码
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                echo '设置Python虚拟环境并安装依赖...'
                script {
                    // 创建虚拟环境（如果不存在）
                    if (!fileExists("${VENV_DIR}/bin/activate")) {
                        sh "python3 -m venv ${VENV_DIR}"
                    }
                    // 在虚拟环境中安装依赖
                    sh """
                        ${VENV_DIR}/bin/pip install --upgrade pip
                        ${VENV_DIR}/bin/pip install -r requirements.txt
                    """
                }
            }
        }

        stage('Run Tests') {
            steps {
                echo '执行Pytest自动化测试...'
                script {
                    // 使用虚拟环境中的pytest执行测试，并生成JUnit格式的XML报告
                    // 注意：`|| true` 确保即使有测试用例失败，流水线也会继续执行后续的发布报告步骤
                    sh "${VENV_DIR}/bin/pytest --junitxml=test-results.xml -v || true"
                }
            }
        }

        stage('Publish Results') {
            steps {
                echo '发布测试报告...'
                // 使用JUnit插件解析XML报告，并在Jenkins界面上展示结果趋势
                junit 'test-results.xml'

                // （可选）如果你生成了Allure报告
                // allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]

                // （可选）归档测试报告文件，供后续下载
                archiveArtifacts artifacts: 'test-results.xml', fingerprint: true
            }
        }
    }

    post {
        always {
            echo 'Pipeline执行完毕。'
            // 此处可添加邮件通知等步骤
        }
        failure {
            echo 'Pipeline执行失败！'
        }
        success {
            echo 'Pipeline执行成功！'
        }
    }
}