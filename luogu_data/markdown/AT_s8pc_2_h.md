# AT_s8pc_2_h Counting 1's

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 分块
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：131072 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_s8pc_2_h

## 题目描述

给定一个长度为 $n$ 的数列。

我们会给出 $Q$ 个查询，每个查询包含一个参数 $q_i$。

- 如果 $q_i$ 为 $1$，则反转区间 $l_i \le i < r_i$ 内的所有位。
- 如果 $q_i$ 为 $2$，则计算并输出区间 $l_i \le i < r_i$ 内的 $1$ 的个数。

请编写一个程序来处理这些查询。最初，该数列中的所有位都初始化为 $0$，并且位置从 $0$ 开始编号。

例如，当 $n=7$，并且查询 $q_i, l_i, r_i$ 如下表所示时，数列状态将会按照下述方式变化：

| 查询 $\{q_i, l_i, r_i\}$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  输出 |
|-----------------|---|---|---|---|---|---|---|--------|
| $\{1, 2, 5\}$      | 0 | 0 | 1 | 1 | 1 | 0 | 0 | -      |
| $\{1, 4, 7\}$      | 0 | 0 | 1 | 1 | 0 | 1 | 1 | -      |
| $\{2, 1, 6\}$      | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 3      |
| $\{1, 0, 4\}$      | 1 | 1 | 0 | 0 | 0 | 1 | 1 | -      |
| $\{2, 3, 7\}$      | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 2      |
| $\{1, 2, 6\}$      | 1 | 1 | 1 | 1 | 1 | 0 | 1 | -      |
| $\{2, 0, 7\}$      | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 6      |

因此，输出结果为：
```
3
2
6
```

## 输入格式

输入通过标准输入提供，格式如下：

> $n$ $Q$  
> $q_1$ $l_1$ $r_1$  
> :  
> :  
> $q_Q$ $l_Q$ $r_Q$

- 第一行包含两个整数，数列长度 $n$ 和查询数量 $Q$，中间以空格分隔。
- 接下来的 $Q$ 行中，每行提供三个整数 $q_i, l_i, r_i$，以空格分隔。
- $q_i$ 表示查询的类型，$l_i, r_i$ 分别表示该查询涉及的区间的左端和右端。
- 请注意，查询范围包括左端点 $l_i$，但不包括右端点 $r_i$。

## 输出格式

对于每个查询 $q_i = 2$，输出区间 $l_i \le i < r_i$ 内的 $1$ 的个数，每个结果占一行。

## 样例

### 样例输入 #1

```text
8 4
1 3 7
2 2 5
1 2 4
2 1 6
```

### 样例输出 #1

```text
2
3
```

### 样例输入 #2

```text
5 3
1 0 3
1 2 5
2 1 4
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
7 7
2 3 4
1 4 6
2 1 5
1 0 7
1 2 5
2 0 7
1 2 3
```

### 样例输出 #3

```text
0
1
4
```

## 提示

- $1 \le n, Q \le 100,000$
- $0 \le l_i < r_i \le n$
- $1 \le q_i \le 2$

### 子任务

子任务 1 [4 分]
- 满足 $1 \le n, Q \le 1,000$。

子任务 2 [12 分]
- 输出查询的总数量不超过 $1,000$ 个。

子任务 3 [36 分]
- 所有输出查询都要求 $l_i, r_i$ 为 $0, n$ 组合。

子任务 4 [48 分]
- 没有附加限制。

 **本翻译由 AI 自动生成**

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_s8pc_2_h Counting 1's

- 作者：_lyl_（UID 1167194）
- 发布时间：2026-04-21 19:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dej4aquw

#### 题意概括

有一个长 $n$ 的数列 $a$，初始时所有元素均为 $0$。

有 $Q$ 次操作，每次操作为区间取反或区间求和。

**注意，查询/更新操作区间为 $[l_i,r_i)$。即包括左端点 $l_i$ 不包括右端点 $r_i$。**

#### 分析

一看到区间更新/查询，我们立刻就会想到线段树/分块。本题所要求的区间取反操作，本人觉得分块更容易实现一点。

不了解分块的建议前往 [OI Wiki](https://oi-wiki.org/ds/decompose/)。

取反操作我们可以用一个 `tag[i]` 维护第 $i$ 个块的懒标记值。

还有额外的注意事项：在 `query` 区间查询时，若第 $i$ 个块的 `tag[i]` 值为 $0$，即多次取反操作累加成不变时，计数可以直接加上 `sum[i]`；若 `tag[i]` 值为 $1$，则应加上 `R[i]-L[i]+1-sum[i]`。因为此时这一块内的 $0$ 与 $1$ 反转了，那这一块的区间和就是这一块内 $0$ 的个数，就是区间长度减去 $1$ 的个数。

其它细节见代码。

[AC记录](https://atcoder.jp/contests/s8pc-2/submissions/75150880)

::::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
inline int read(){
	int x=0,f=1;
	char ch=getchar();
	while(!isdigit(ch)){if(ch=='-')f=-1;ch=getchar();}
	while(isdigit(ch)){x=(x<<3)+(x<<1)+(ch^48);ch=getchar();}
	return x*f;
}
inline void write(int x){
	if(x<0)x=-x,putchar('-');
	if(x>9)write(x/10);
	putchar(x%10+48);
}
//忽略这个快读快写
const int maxn=1e5+5;
int n,m,op,x,y,a[maxn],pos[maxn],len;
//用op,x,y是因为作者在学校OJ上做的题，搬运时变量名改了，作者用原题机找到了此题，懒得改变量名了
int sum[maxn],L[maxn],R[maxn],tag[maxn];
//变量名含义自行学习分块后就能理解了
//len为每一块的长度
void build(){
	int cnt=(n+len-1)/len;
	for(int i=1;i<=n;i++){
		pos[i]=(i-1)/len;
		sum[pos[i]]+=a[i];
	}
	for(int i=0;i<cnt;i++)
		L[i]=i*len+1,R[i]=min((i+1)*len,n);
}
//build与模板无区别，不再赘述
void update(int l,int r){
	int bl=pos[l],br=pos[r];
	if(bl==br){
		for(int i=l;i<=r;i++){
			a[i]^=1;//同一块内，直接更新
			sum[bl]+=(a[i]?1:-1);//简便一点
            /*可以写成：
            if(a[i]==1)sum[bl]++;
            else sum[bl]--;
            */
		}
		return;
	}
	for(int i=l;i<=R[bl];i++)a[i]^=1,sum[bl]+=(a[i]?1:-1);
    //左侧散块，直接暴力
	for(int i=bl+1;i<br;i++)tag[i]^=1;
    //中间整块，记录懒标记
	for(int i=L[br];i<=r;i++)a[i]^=1,sum[br]+=(a[i]?1:-1);
    //右侧散块，直接暴力
}
int query(int l,int r){
	int bl=pos[l],br=pos[r],res=0;
	if(bl==br)
		for(int i=l;i<=r;i++)
			res+=(a[i]^tag[bl]);//记得算上懒标记
	else{
		for(int i=l;i<=R[bl];i++)res+=(a[i]^tag[bl]);
        //记得算上懒标记
		for(int i=bl+1;i<br;i++){
			if(!tag[i])res+=sum[i];
			else res+=R[i]-L[i]+1-sum[i];
            //注意要点
		}
		for(int i=L[br];i<=r;i++)res+=(a[i]^tag[br]);
        //记得算上懒标记
	}
	return res;
}
signed main(){
	n=read(),m=read();
    //忽略快读快写，自行使用任意输入输出方式即可
	len=sqrt(n);
	build();
	while(m--){
		op=read(),x=read(),y=read();
		if(op==1)update(x,y-1);//注意不包括右端点
		else write(query(x,y-1)),putchar('\n');
	}
	return 0;
}
```
::::

---

