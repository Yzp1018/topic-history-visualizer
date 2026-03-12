"""
Streamlit Web应用
课题历史可视化工具
"""

import streamlit as st
import pandas as pd
import json
from pathlib import Path
import sys
from datetime import datetime
import tempfile

# 添加src目录到路径
sys.path.append(str(Path(__file__).parent / "src"))

from data_fetcher import DataFetcher
from parser import TopicParser
from summarizer_ai import AISummarizer
from iterative_generator import IterativeGenerator
from graph_builder import GraphBuilder
from visualizer_3d_fixed import Visualizer3D


def main():
    st.set_page_config(
        page_title="课题历史可视化工具",
        page_icon="📊",
        layout="wide"
    )
    
    # 初始化session state
    if 'current_result' not in st.session_state:
        st.session_state.current_result = None
    if 'iteration_count' not in st.session_state:
        st.session_state.iteration_count = 0
    
    # 标题
    st.title("📊 课题历史可视化工具")
    st.markdown("""
    自动从网络和PDF中提取课题发展历史，生成交互式知识图谱和时间轴。
    """)
    
    # 侧边栏
    with st.sidebar:
        st.header("设置")
        
        # 时间范围选择
        st.subheader("🕐 时间范围")
        year_range = st.slider(
            "选择年份范围",
            min_value=-3000,
            max_value=2026,
            value=(-2000, 2026),
            step=10,
            help="选择要显示的时间范围"
        )
        
        max_events = st.slider("最大事件数量", 5, 50, 20)
        verbose = st.checkbox("详细输出", value=False)
        
        # API密钥输入
        st.markdown("---")
        st.subheader("🤖 AI设置")
        api_key = st.text_input(
            "OpenAI API密钥",
            type="password",
            help="输入OpenAI API密钥以使用AI总结功能（可选）"
        )
        
        st.markdown("---")
        st.subheader("🔄 迭代设置")
        iteration_step = st.slider(
            "每次迭代增加事件数",
            min_value=5,
            max_value=20,
            value=10,
            help="点击'增加节点'时增加的事件数量"
        )
        
        st.markdown("---")
        st.markdown("### 数据来源")
        st.markdown("- GitHub")
        st.markdown("- arXiv")
        st.markdown("- 维基百科")
        st.markdown("- PDF文件")
    
    # 主界面
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📝 输入课题信息")
        
        topic = st.text_input("课题名称", placeholder="例如：生成对抗网络 (GANs)")
        
        description = st.text_area(
            "课题说明",
            placeholder="请描述课题的背景、发展历程、关键人物等...",
            height=150
        )
        
        uploaded_file = st.file_uploader(
            "上传PDF文件（可选）",
            type=['pdf'],
            help="上传相关论文、报告等PDF文件"
        )
    
    with col2:
        st.subheader("🔧 选项")
        
        data_sources = st.multiselect(
            "数据来源",
            ["GitHub", "arXiv", "维基百科", "Google Scholar"],
            default=["GitHub", "arXiv", "维基百科"]
        )
        
        output_format = st.selectbox(
            "输出格式",
            ["HTML", "JSON", "Both"],
            index=0
        )
        
        st.markdown("---")
        
        # 主要操作按钮
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("🚀 生成历史图谱", type="primary"):
                if not topic:
                    st.error("请输入课题名称")
                    return
                
                with st.spinner("正在生成历史图谱..."):
                    try:
                        # 执行处理流程
                        result = process_topic(
                            topic=topic,
                            description=description,
                            uploaded_file=uploaded_file,
                            data_sources=data_sources,
                            max_events=max_events,
                            year_range=year_range,
                            verbose=verbose,
                            api_key=api_key
                        )
                        
                        # 保存结果到session state
                        st.session_state.current_result = result
                        st.session_state.iteration_count = 1
                        st.session_state.topic = topic
                        st.session_state.description = description
                        st.session_state.uploaded_file = uploaded_file
                        st.session_state.data_sources = data_sources
                        st.session_state.year_range = year_range
                        
                        # 显示结果
                        display_results(result, topic, output_format, year_range)
                        
                    except Exception as e:
                        st.error(f"处理过程中出现错误: {str(e)}")
                        if verbose:
                            st.exception(e)
        
        with col_btn2:
            if st.button("➕ 增加节点 (迭代)"):
                if st.session_state.current_result is None:
                    st.warning("请先生成历史图谱，然后再迭代增加节点")
                else:
                    with st.spinner(f"正在迭代增加节点 (第{st.session_state.iteration_count + 1}次)..."):
                        try:
                            # 基于当前结果迭代增加节点
                            current_nodes = len(st.session_state.current_result['nodes'])
                            new_max_events = current_nodes + iteration_step
                            
                            result = process_topic(
                                topic=st.session_state.topic,
                                description=st.session_state.description,
                                uploaded_file=st.session_state.uploaded_file,
                                data_sources=st.session_state.data_sources,
                                max_events=new_max_events,
                                year_range=st.session_state.year_range,
                                verbose=verbose,
                                api_key=api_key
                            )
                            
                            # 更新session state
                            st.session_state.current_result = result
                            st.session_state.iteration_count += 1
                            
                            # 显示结果
                            display_results(result, st.session_state.topic, output_format, st.session_state.year_range)
                            
                            st.success(f"✅ 成功增加节点！当前节点数: {len(result['nodes'])} (第{st.session_state.iteration_count}次迭代)")
                            
                        except Exception as e:
                            st.error(f"迭代过程中出现错误: {str(e)}")
                            if verbose:
                                st.exception(e)
    
    # 显示当前结果（如果存在）
    if st.session_state.current_result is not None:
        st.markdown("---")
        st.subheader("🔄 当前迭代状态")
        
        col_status1, col_status2, col_status3 = st.columns(3)
        with col_status1:
            st.metric("当前迭代次数", st.session_state.iteration_count)
        with col_status2:
            st.metric("当前节点数", len(st.session_state.current_result['nodes']))
        with col_status3:
            st.metric("当前边数", len(st.session_state.current_result['edges']))
        
        # 时间范围过滤显示
        st.subheader("🕐 时间范围过滤")
        
        year_range_display = st.slider(
            "调整显示范围",
            min_value=-3000,
            max_value=2026,
            value=st.session_state.year_range,
            step=10,
            key="year_range_display"
        )
        
        # 重新显示结果（应用时间范围过滤）
        if st.button("应用时间范围过滤"):
            filtered_result = filter_by_year_range(
                st.session_state.current_result,
                year_range_display
            )
            
            display_results(
                filtered_result,
                st.session_state.topic,
                output_format,
                year_range_display
            )
    
    # 示例部分
    st.markdown("---")
    st.subheader("📚 示例课题")
    
    col3, col4, col5 = st.columns(3)
    
    with col3:
        if st.button("GANs (生成对抗网络)"):
            st.session_state.example_topic = "GANs"
            st.session_state.example_desc = "生成对抗网络的发展历程"
    
    with col4:
        if st.button("Transformer"):
            st.session_state.example_topic = "Transformer"
            st.session_state.example_desc = "Transformer模型的发展历程"
    
    with col5:
        if st.button("皇帝权力变化"):
            st.session_state.example_topic = "中国皇帝权力演变史"
            st.session_state.example_desc = "从秦始皇到溥仪的皇帝权力变化历程"
    
    # 如果有示例数据，填充到输入框
    if 'example_topic' in st.session_state:
        st.query_params.topic = st.session_state.example_topic
        st.query_params.description = st.session_state.example_desc


def process_topic(topic, description, uploaded_file, data_sources, max_events, year_range, verbose, api_key=None):
    """处理课题"""
    
    # 初始化模块
    fetcher = DataFetcher()
    parser = TopicParser()
    # 初始化迭代生成器（使用侧边栏输入的API密钥）
    generator = IterativeGenerator(api_key=api_key)
    graph_builder = GraphBuilder()
    visualizer = Visualizer3D()
    
    results = {}
    
    # Step 1: 数据抓取
    if verbose:
        st.write("📊 正在抓取网络资料...")
    
    github_data = []
    arxiv_data = []
    wiki_data = {}
    
    if "GitHub" in data_sources:
        github_data = fetcher.search_github(topic, max_results=5)
    
    if "arXiv" in data_sources:
        arxiv_data = fetcher.search_arxiv(topic, max_results=5)
    
    if "维基百科" in data_sources:
        wiki_data = fetcher.search_wikipedia(topic)
    
    # 解析PDF
    pdf_content = ""
    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            pdf_content = fetcher.parse_pdf(tmp_file.name)
    
    # Step 2: 解析课题说明
    if verbose:
        st.write("🔍 正在解析课题说明...")
    
    all_text = description or ""
    all_text += f"\n\nGitHub: {len(github_data)} 个项目"
    all_text += f"\n\narXiv: {len(arxiv_data)} 篇论文"
    if pdf_content:
        all_text += f"\n\nPDF: {pdf_content[:1000]}"
    
    key_info = parser.extract_key_info(all_text)
    
    # Step 3: AI总结事件
    if verbose:
        st.write("🤖 正在总结关键事件...")
    
    events = generator.generate_events_iterative(
        topic=topic,
        description=description,
        github_data=github_data,
        arxiv_data=arxiv_data,
        wiki_data=wiki_data,
        target_count=max_events,
        iteration_step=10
    )
    
    # 应用时间范围过滤
    filtered_events = [
        event for event in events
        if year_range[0] <= event.get('year', 0) <= year_range[1]
    ]
    
    # Step 4: 构建知识图谱
    if verbose:
        st.write("🗺️ 正在构建知识图谱...")
    
    nodes, edges = graph_builder.build_graph(filtered_events)
    timeline = graph_builder.build_timeline(filtered_events)
    
    # Step 5: 生成可视化
    if verbose:
        st.write("🎨 正在生成3D可视化...")
    
    timeline_html = visualizer.create_3d_timeline(timeline, topic)
    graph_html = visualizer.create_3d_knowledge_graph(nodes, edges, topic)
    
    # 保存结果
    results = {
        'topic': topic,
        'events': filtered_events,
        'nodes': nodes,
        'edges': edges,
        'timeline': timeline,
        'timeline_html': timeline_html,
        'graph_html': graph_html,
        'statistics': graph_builder.get_graph_statistics(nodes, edges),
        'year_range': year_range
    }
    
    return results


def filter_by_year_range(result, year_range):
    """根据时间范围过滤结果"""
    
    # 过滤事件
    filtered_events = [
        event for event in result['events']
        if year_range[0] <= event.get('year', 0) <= year_range[1]
    ]
    
    # 重新构建图谱
    graph_builder = GraphBuilder()
    nodes, edges = graph_builder.build_graph(filtered_events)
    timeline = graph_builder.build_timeline(filtered_events)
    
    # 重新生成可视化
    visualizer = Visualizer3D()
    timeline_html = visualizer.create_3d_timeline(timeline, result['topic'])
    graph_html = visualizer.create_3d_knowledge_graph(nodes, edges, result['topic'])
    
    return {
        'topic': result['topic'],
        'events': filtered_events,
        'nodes': nodes,
        'edges': edges,
        'timeline': timeline,
        'timeline_html': timeline_html,
        'graph_html': graph_html,
        'statistics': graph_builder.get_graph_statistics(nodes, edges),
        'year_range': year_range
    }


def display_results(results, topic, output_format, year_range):
    """显示结果"""
    
    st.success(f"✅ {topic} 历史图谱生成完成！")
    
    # 显示时间范围
    st.info(f"🕐 显示时间范围: {year_range[0]}年 - {year_range[1]}年")
    
    # 统计信息
    st.subheader("📊 统计信息")
    stats = results['statistics']
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("节点数量", stats['total_nodes'])
    with col2:
        st.metric("边数量", stats['total_edges'])
    with col3:
        st.metric("时间跨度", f"{stats['year_span']}年")
    with col4:
        st.metric("平均连接", f"{stats['avg_degree']:.1f}")
    
    # 显示时间轴
    st.subheader("🕐 时间轴")
    
    if output_format in ["HTML", "Both"]:
        # 显示HTML时间轴
        timeline_html = results['timeline_html']
        
        # 创建临时HTML文件并显示
        with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
            f.write(timeline_html)
            temp_file = f.name
        
        # 在Streamlit中显示HTML
        with open(temp_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        st.components.v1.html(html_content, height=500, scrolling=True)
    
    # 显示知识图谱
    st.subheader("🕸️ 知识图谱")
    
    if output_format in ["HTML", "Both"]:
        graph_html = results['graph_html']
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
            f.write(graph_html)
            temp_file = f.name
        
        with open(temp_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        st.components.v1.html(html_content, height=700, scrolling=True)
    
    # 显示事件列表
    st.subheader("📋 关键事件")
    
    events_df = pd.DataFrame(results['events'])
    if not events_df.empty:
        st.dataframe(
            events_df[['year', 'title', 'person', 'source']],
            use_container_width=True,
            hide_index=True
        )
    
    # 下载选项
    st.subheader("💾 下载结果")
    
    col_download1, col_download2, col_download3 = st.columns(3)
    
    with col_download1:
        # JSON数据
        json_data = {
            'metadata': {
                'topic': topic,
                'created_at': datetime.now().isoformat(),
                'statistics': results['statistics'],
                'year_range': year_range
            },
            'nodes': results['nodes'],
            'edges': results['edges'],
            'timeline': results['timeline']
        }
        
        st.download_button(
            "下载JSON数据",
            data=json.dumps(json_data, ensure_ascii=False, indent=2),
            file_name=f"{topic.replace(' ', '_')}_graph.json",
            mime="application/json"
        )
    
    with col_download2:
        # 时间轴HTML
        st.download_button(
            "下载时间轴HTML",
            data=results['timeline_html'],
            file_name=f"{topic.replace(' ', '_')}_timeline.html",
            mime="text/html"
        )
    
    with col_download3:
        # 知识图谱HTML
        st.download_button(
            "下载知识图谱HTML",
            data=results['graph_html'],
            file_name=f"{topic.replace(' ', '_')}_graph.html",
            mime="text/html"
        )


if __name__ == "__main__":
    main()