# AT_joi2021_yo2_d 安全点検 (Safety Inspection)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2021_yo2_d

## 题目描述

在 JOI 市有一条恒长不变的道路，它可以被看作是一条数轴。数轴上的每一个点都用一个实数坐标来表示。沿这条路分布着 $N$ 个设施，这些设施按坐标从小到大依次标记为 $1$ 到 $N$。设施 $i$ 位于坐标 $A_i$。

JOI 市计划对这些设施进行安全检查。对每个设施 $i$，需要进行 $B_i$ 个独立的检查项目。目前有 $K$ 名工人参与这次检查。在开始检查时，所有工人都位于坐标 $0$。进行检查时，工人每分钟可以选择以下两种操作之一：

- 向任意方向移动 $1$ 个单位距离。
- 在当前坐标对一个检查项目进行检查。

要完成这次检查任务，所有设施的每个检查项目都必须至少由一名工人检查。

根据给定的工人数和设施的信息，请编写程序计算完成所有安全检查所需的最短时间（分钟）。

## 输入格式

输入以如下格式提供：
> $N$ $K$ $A_1$ $A_2$ $\cdots$ $A_N$ $B_1$ $B_2$ $\cdots$ $B_N$

## 输出格式

输出一个整数，表示完成所有安全检查所需的最短时间（分钟）。

## 样例

### 样例输入 #1

```text
3 3
1 3 4
4 2 4
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
6 1
1 4 5 6 11 15
12 5 9 8 10 4
```

### 样例输出 #2

```text
63
```

### 样例输入 #3

```text
6 2
1 4 5 6 11 15
12 5 9 8 10 4
```

### 样例输出 #3

```text
35
```

### 样例输入 #4

```text
6 5
1 4 5 6 11 15
12 5 9 8 10 4
```

### 样例输出 #4

```text
19
```

## 提示

- $1 \leq N \leq 100\,000$：设施数目。
- $1 \leq K \leq 10^{9}$：工人数。
- $1 \leq A_i \leq 10^{9}$：设施 $i$ 的坐标。
- $A_i < A_{i+1}$ ($1 \leq i \leq N-1$)：设施坐标递增。
- $1 \leq B_i \leq 10^{9}$：每个设施需要检查的项目数。

### 子任务
1. ($3$ 分) $K = 1$。
2. ($15$ 分) $K = 2$。
3. ($82$ 分) 没有额外限制。

### 样例解释

例如，可以通过以下步骤在 $7$ 分钟内完成检查。三名工人分别编号为工人 $1, 2, 3$：
1. 工人 $1, 2, 3$ 移动到坐标 $1$。
2. 工人 $1, 2, 3$ 各自完成设施 $1$ 的一个检查项目。
3. 工人 $1, 2$ 移动到坐标 $2$，工人 $3$ 继续检查设施 $1$ 的一个项目。
4. 工人 $1, 2$ 移动到坐标 $3$，工人 $3$ 移动到坐标 $2$。
5. 工人 $1, 2$ 移动到坐标 $4$，工人 $3$ 移动到坐标 $3$。
6. 工人 $1, 2$ 各自完成设施 $3$ 的一个检查项目，工人 $3$ 完成设施 $2$ 的一个检查项目。
7. 工人 $1, 2$ 各自再完成设施 $3$ 的一个检查项目，工人 $3$ 再完成设施 $2$ 的一个检查项目。

任何情况下都无法在 $7$ 分钟内完成检查，因此输出 $7$。

 **本翻译由 AI 自动生成**

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_joi2021_yo2_d 安全点検 (Safety Inspection)

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-08-01 13:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/72gpew7y

首先瞪一眼就知道是二分答案。然后考虑能否让所有工人在 $t$ 的时间内完成工作。

下面称向右移 $1$ 位的操作为“移动”，检查是否故障的操作为“工作”。

:::::warning[贪心问题 $1$]{open}

是否会出现样例 $1$ 解释那样，让某个工人在第一个开始修复的位置之后跳过某个位置（扔给队友完成，然后继续工作的情况？

::::error[如果你不理解我在说什么]
![](https://cdn.luogu.com.cn/upload/image_hosting/o6h1rvta.png)
::::

:::::

::::success[结论]

不会出现。

考虑以下情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/cj73up8z.png)

和下面的情况对比：

![](https://cdn.luogu.com.cn/upload/image_hosting/6hf9svsn.png)

显然下面的情况，工人 $2$ 走的路程更少，显然更优。

有人可能会说，万一工人 $1$ 自己处理 $x_2$ 位置的工作就超时了。其实这样的话，让工人 $2$ 到 $x_2$ 位置处理就可以了，显然不劣于第一种情况（工作总数和移动距离是一样的）。

![](https://cdn.luogu.com.cn/upload/image_hosting/3zt35y60.png)

所以一个工人的工作位置必然是一段区间。

::::

::::warning[贪心问题 $2$]{open}
是否会出现两个工人一起走共同工作的情况？

就像这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/0e0ehx9c.png)

（两个人同时开始工作，同时在一个点工作，同时完成工作）
::::

::::success[结论]
不会！

因为你会发现：

![](https://cdn.luogu.com.cn/upload/image_hosting/sxp6zy1m.png)

这样第一个工人无需走 $[x_2,x_3]$ 这一段，显然比一开始的情况好。
::::

::::warning[贪心问题 $3$]{open}
当一个工人结束了某个位置的工作之后，剩余时间不足以支撑他完成下一个位置的工作，那他是就地停止还是撑到下一个位置，在有限的时间内尽可能完成自己的工作呢？
::::

::::success[结论]
很显然的结论：你还是尽量让他多干点活。
::::

最后我们得到了一个贪心策略：模拟某个工人的过程，如果多这个位置不会超时（上一个位置 $lst$ 到这里 $b_i$ 的和加上这个位置 $a_i$ 的和 $\le t$），那么就干完这个位置的活；否则就尽自己所能（看看走到这个位置剩多久干多久的活）干点活为其他工人提供便利。

但是有可能有些位置任务实在太多了，导致很多工人只在这个点上干活都干不完。这样的情况我们加一个特判就能解决：考虑工人走到这个位置（前面什么都不干之后剩余时间为 $r$），上一个工人干完之后这个位置剩余 $w$ 个任务，那么只需再安插 $\lfloor \dfrac{w}{r}\rfloor+1$ 个工人即可。注意这个 $+1$，他可以去下一个位置干活。所以这时要更新 $lst$。

注意边界：如果第 $n$ 个位置 $w\bmod r=0$，那么你无需为了下一个位置再安排一个工人，就不需要 $+1$ 了。

由于某些工人干活的过程中，一些位置的 $b_i$ 会改变，所以需要用树状数组维护 $b_i$ 的和，复杂度 $\operatorname{O}(n\log n\log V)$。其实也可以维护一个变量表示这个工人消耗了多少时间，也不难写，这样复杂度是 $\operatorname{O}(n\log V)$。

::::success[$\operatorname{O}(n\log n\log V)$ 的代码]
```
#include<bits/stdc++.h>
#define ll long long
#define fi first
#define se second
#define fastio ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
#define ls (now<<1)
#define rs ((now<<1)|1)
#define int long long
using namespace std;
const int N=200005;
ll a[N],b[N],sum[N]; 
int n,m;
struct bittree{
	ll tr[N];
	int lowbit(int x){
		return x&(-x);
	}
	void init(){
		memset(tr,0,sizeof tr);
	}
	void update(int now,ll x){
		while(now<=n){
			tr[now]+=x;
			now+=lowbit(now);
		}
	}
	ll qsum(int now){
		ll res=0;
		while(now){
			res+=tr[now];
			now-=lowbit(now);
		}
		return res;
	}
	ll query(int l,int r){
		return qsum(r)-qsum(l-1);
	}
}tr; 
bool check(ll t){
	int lst=1,cnt=0;
	tr.init();
	for(int i=1;i<=n;i++){
		tr.update(i,b[i]);
	}
	cnt=1;
	for(int i=1;i<=n;i++){
		if(a[i]+tr.query(lst,i)>t){
			ll r=(t-(a[i]+tr.query(lst,i-1)));
			if(r>0)tr.update(i,-r);
			if(tr.query(i,i)){
				r=t-a[i];
				if(r<=0)return false;
				ll w=tr.query(i,i);
				cnt+=w/r;
				tr.update(i,-(w/r*r));	
				lst=i;
				if(i!=n||tr.query(i,i)!=0)cnt++;
			}
		}
	}
	return cnt<=m;
}
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	fastio;
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++){
		cin>>b[i];
		tr.update(i,b[i]);
	}
	ll l=1,r=1000000000000000000,ans=0;
	while(l<=r){
		ll mid=(l+r)>>1;
		if(check(mid)){
			ans=mid;
			r=mid-1;
		}
		else l=mid+1;
	}
	cout<<ans<<'\n';
	return 0;
}
```

::::

---

### 题解 2：题解：AT_joi2021_yo2_d 安全点検 (Safety Inspection)

- 作者：dH_Hb（UID 972511）
- 发布时间：2025-12-20 17:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/idu6tjfo

## First

可以做[这道题](https://www.luogu.com.cn/problem/P14333)。

## Idea

注意到答案具有单调性，考虑二分答案。

设当前二分的答案为 $mid$，则每个建筑工地都有两种状态。

1.如果当前工地只需一个工人干都可以在 $mid$ 的时间内完成，就让一个人干，干完还有剩余时间的话就去下一个工地干活。

2.一个人干不完！就让尽量少的人在这个工地干活，如果可以在中途减少几个人去下一个工地干活，就让一些人去下一个工地干活。

## Code

需要注意，起点为 $0$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+10;
const int maxn=1e18;
int n,k,a[N],b[N],bl[N],ans;
bool check(int mid){
	int now=k;
	for(int i=1;i<=n;i++){
		bl[i]=b[i]; //因为需要改变数组中的值，所以设个数组代替一下
	}
	for(int i=1;i<=n;i++){
		if(bl[i]<0){ //干多了
			int tim=-bl[i];
			if(tim>a[i+1]-a[i]){
				bl[i+1]-=(tim-(a[i+1]-a[i]));
			}
		}else{ //没干完
			int u=bl[i]/(mid-a[i]);
			if(bl[i]%(mid-a[i])!=0){
				u++;
			}
			now-=u;
			if(now<0) return 0;
			int tim=u*(mid-a[i]);
			tim-=bl[i];
			if(tim>a[i+1]-a[i]){
				bl[i+1]-=(tim-(a[i+1]-a[i]));
			}
		}
	}
	return 1;
}
signed main(){

	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);

	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++){
		cin>>b[i];
//		sum[i]=b[i]+sum[i-1];
	}
	int l=a[n]+1,r=maxn,mid;
	while(l<=r){
		mid=(l+r)/2;
		if(check(mid)){
			ans=mid;
			r=mid-1;
		}else{
			l=mid+1;
		}
	}
	cout<<ans;
	
	return 0;
}

```

---

