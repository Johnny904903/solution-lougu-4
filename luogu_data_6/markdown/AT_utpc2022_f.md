# AT_utpc2022_f K inversions

- 难度：省选/NOI−（difficulty=6）
- 标签：树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2022_f

## 题目描述

给定一个 $ (1, 2, \ldots, N) $ 的排列 $ P = (P_1, P_2, \ldots, P_N) $，以及一个整数 $ K $。

请计算，若执行下面的伪代码算法，式 (1) 将被执行多少次？

```
for (int i = 1; i <= N; i++) {
    for (int j = 1; j <= N - i - K + 2; j++) {
        if ((P[j], P[j + 1], ..., P[j + K - 1]) 没有按升序排列) {
            将 (P[j], P[j + 1], ..., P[j + K - 1]) 升序排序 ... (1)
        }
    }
}
```

## 输入格式

输入从标准输入中给出，格式如下：

> $ N $   $ K $   $ P_1 $   $ P_2 $   $ \ldots $   $ P_N $

## 输出格式

输出式 (1) 被执行的次数，输出一行即可。

## 样例

### 样例输入 #1

```text
4 2
1 3 4 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6 3
5 1 6 4 3 2
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
20 7
10 17 8 1 16 13 14 5 20 19 4 15 18 3 11 2 12 9 7 6
```

### 样例输出 #3

```text
23
```

## 提示

### 样例解释 1

当 $ (i, j) = (1, 1) $ 时，$ (P_1, P_2) = (1, 3) $，不执行式 (1)。

当 $ (i, j) = (1, 2) $ 时，$ (P_2, P_3) = (3, 4) $，不执行式 (1)。

当 $ (i, j) = (1, 3) $ 时，$ (P_3, P_4) = (4, 2) $，执行一次式 (1)，$(P_3, P_4)$ 变为 $(2, 4)$。

当 $ (i, j) = (2, 1) $ 时，$ (P_1, P_2) = (1, 3) $，不执行式 (1)。

当 $ (i, j) = (2, 2) $ 时，$ (P_2, P_3) = (3, 2) $，执行一次式 (1)，$(P_2, P_3)$ 变为 $(2, 3)$。

当 $ (i, j) = (3, 1) $ 时，$ (P_1, P_2) = (1, 2) $，不执行式 (1)。

合计式 (1) 被执行了 $ 2 $ 次，所以答案为 $ 2 $。

### 数据范围

- 输入均为整数。
- $ 2 \leq K \leq N \leq 2\times 10^5 $
- $ P $ 为 $ (1,2,\ldots,N) $ 的一个排列。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_utpc2022_f K inversions

- 作者：chenzefan（UID 1046121）
- 发布时间：2026-10-19 09:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9bjbwgyh

[题目传送门](https://www.luogu.com.cn/problem/AT_utpc2022_f)
## 思路
考虑暴力，发现对于区间 $[l,l+k-1]$，在这之前，$[l-1,l+k-2]$ 已经有序，也就是将 $P_{l+k-1}$ 插入这个区间内，可以维护一个堆。

$k=2$ 就是计算逆序对个数。由此启发，我们可以记录一个 $cnt_i$ 表示前 $i-1$ 个数中，有多少项比 $P_i$ 大。可以树状数组求。

观察到对于区间 $[l,l+k-1]$ 排序的时候，$P_{l+k-1}$ 最多也只能达到 $l$ 的位置，因为再往前就不在排序范围内了。那么经过一轮的 $cnt_i$ 就可以更新了：$\max(0,cnt_i-(k-1))\rightarrow cnt_i$。最后的答案为 $\displaystyle\sum_{i=1}^n \left\lceil\dfrac{cnt_i}{k-1}\right\rceil$。更新可以动态维护一个堆。

但仅仅是这样的话是错的。我们更新 $cnt_i$ 的前提是之前有 $k-1$ 个比 $P_i$ 大。那如果之前没有 $k-1$ 个数呢？

一个反例：
```
3 3
3 2 1
```
按照我们的思路算出来应该是 $2$，但实际答案为 $1$。我们发现 $[1,k]$ 的答案多算了。一开始减掉即可。

时间复杂度 $O(n\log n)$。
## 代码
::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
int t,n,k,a[N],tree[N],cnt[N],ans;
priority_queue <int> q;
int lowbit(int x){return x&(-x);}
void update(int x,int d){while(x<=n) tree[x]+=d,x+=lowbit(x);}
int query(int x){
	int ans=0;
	while(x) ans+=tree[x],x-=lowbit(x);
	return ans;
}
signed main(){
	scanf("%lld%lld",&n,&k);
	for(int i=1;i<=n;i++) scanf("%lld",a+i);
	for(int i=1;i<=n;i++) cnt[i]=i-1-query(a[i]),update(a[i],1);
	for(int i=1;i<=k;i++) q.push(a[i]),ans+=(cnt[i]!=0);
	ans=min(0ll,1-ans);
	int p=k,i=1;
	while(p<=n){
		int now=0;
		for(int j=p+1;j<=min(n,p+k-1);j++)
			if(q.top()>a[j]) q.pop(),q.push(a[j]),now+=(cnt[j]>i*(k-1));
		p+=k-1,i++,ans-=max(0ll,now-1);
	}
	for(int i=1;i<=n;i++) ans+=(cnt[i]+k-2)/(k-1);
	printf("%lld",ans);
	return 0;
}
```
::::
撒花！

---

### 题解 2：题解：AT_utpc2022_f K inversions

- 作者：kind_Ygg（UID 926886）
- 发布时间：2026-10-13 19:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hlc5i4qd

这个题很有趣，是个好题。

首先要找性质嘛。

::::info[性质 1]
经过每一轮，确定后缀长度至少增加 1。
::::success[证明]
显然。
::::
::::info[性质 2]
如果一个数此时前面比他大的数为 $c_i$ 个，那么经过这一轮 $c_i\leftarrow \max(0,c_i-(k-1))$。
::::success[证明]
~~显然~~

考虑对于除了每一轮第一次对于 $[1,k]$ 的排序，发现如果当前排序的区间是 $[l,l+k-1]$，由于前面的排序，会把长度 $l+k-2$ 前缀的前 $k$ 大的值依次从小到大排到 $[l-1,l+k-2]$ 的位置，对于第 $l+k-1$ 个位置上的数，会尽可能跳过前面比他大的数，所以理想情况下是跳过 $k-1$ 个数（$[l,l+k-2]$ 中的数），但是如果 $c_{l+k-1}<k-1$，就只能把比他大的数全部跳过。
::::

由于性质 2，我们可以用 BIT 找逆序对来确定一个数的 $c_i$ 值，根据上面的式子得出贡献是 $d_i=\lceil \frac{c_i}{k-1} \rceil$。

但是，性质 2 有一个前提条件，**除了每一轮第一次对于 $[1,k]$ 的排序**。那么对于这第一次排序我们应该特殊处理，为什么？因为第一次排序可以让多个数往前跳，因此我们将这一轮跳到 $[1,k]$ 的数记录个数，然后我们只需要一次排序就可以直接将这些数的 $c_i$ 清 0，也就是对于 $d_i=t$ 并且 $i-(d_i-1)(k-1)\le k$ 的数拍进桶里面，最后桶大小为 $K$ 将总答案减去 $K-1$ 即可。

---

### 题解 3：题解：AT_utpc2022_f K inversions

- 作者：lovely_qiqi（UID 724951）
- 发布时间：2026-10-19 20:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kds7jfqq

## 思路

> 这种题做不出来，那咋办？

对于逆序对类问题，一个常用的 trick 是只看每个点左侧比它大的数的个数。设

$$c_i=\#\{j<i\mid P_j>P_i\}$$

表示位置 $i$ 处元素的逆序对数量，也就是它需要"越过"的数的个数。

把内层循环的一次执行看作一次操作，可以发现：当处理到 $i$ 时，它前面的 $k-1$ 个位置恰好能容纳当前所有比它大的、尚未被越过的数，所以每次只要能消掉 $k-1$ 个就一定能消掉 $k-1$ 个；最后不足 $k-1$ 个时，则可以在一轮内全部处理完。

又注意到，在一次操作中，对于 $i$ 而言，只存在唯一一个窗口左端点 $j$ 会使它向左移动：一旦窗口扫过这个 $j$，此后对于 $j$ 往后的位置，$i$ 左侧都不再存在比它大的数，因而本轮不会再触发。所以只需求出每个 $i$ 对应的那个 $j$ 即可。根据上述过程并结合模拟可得：在第 $r$ 轮时，

$$j=\max(1,\ i-r(k-1))$$

为方便，定义

$$d_i=\left\lceil\frac{c_i}{k-1}\right\rceil$$

表示 $i$ 能够进行的轮数。把贡献分成两部分处理：

### 一、$j>1$

此时等价于

$$r\le \left\lfloor\frac{i-2}{k-1}\right\rfloor$$

由于 $r$ 和 $i$ 固定后，$j=i-r(k-1)$ 是唯一的（不会受到 $\max$ 的限制），所以可以直接把这一部分累加到答案上：

$$\text{ans}\mathrel{+}=\min\left(d_i,\ \left\lfloor\frac{i-2}{k-1}\right\rfloor\right)$$

### 二、$j=1$

考虑哪些轮次 $r$ 会产生 $j=1$ 的贡献。显然这要求存在某个 $i$ 满足

$$d_i\ge r \quad\text{且}\quad i-r(k-1)\le 1$$

后面这个条件 $i-r(k-1)\le 1$ 说明 $i$ 落在一个前缀内；而前一个条件只需对这个前缀取 $d_i$ 的前缀最大值，再与枚举的 $r$ 作比较即可。

---

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 500010 
using namespace std;
int n,k,ans,x,c[N],tr[N],a[N];
void add(int x){for(;x<=n;x+=x&-x) tr[x]++;}
int sum(int x){
	int res=0;
	for(;x;x-=x&-x) res+=tr[x];
	return res;
}
signed main(){
    ios::sync_with_stdio(false);
    cin>>n>>k;k--;
    for(int i=1;i<=n;i++){
    	cin>>x;
    	c[i]=(i-1-sum(x)+k-1)/k;
    	add(x);
    	a[i]=max(a[i-1],c[i]);
	}
	for(int i=k+2;i<=n;i++) ans+=min(c[i],(i-2)/k);
	for(int i=1;i<=a[n];i++) if(a[min(n,i*k+1)]>=i) ans++;
    cout<<ans<<"\n";
    return 0;
}
```

---

### 题解 4：题解：AT_utpc2022_f K inversions

- 作者：GCSG01（UID 1032267）
- 发布时间：2026-10-15 19:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y9rxrd5x

### Solution

对于一个 $i$，记 $pre_i$ 表示逆序对个数，则当 $pre_i>0$ 时，一定会进行一次排序。

同时，在这次排序过后，有 $pre_i\leftarrow \max(0,pre_i-(k-1))$。

感性理解可以看成在这个长度为 $k$ 的滑动窗口中，最坏情况下前面 $k-1$ 个数都大于 $a_i$，则这次排完序后这 $k-1$ 个数都会到后面去。

此时不难得到答案：$\sum_{i=1}^{n}{\lceil \frac{pre_i}{k-1}\rceil}$。

但过不了第三个样例。

再次手模可以发现对于第一个区间 $[1,k]$，一次排序后 $i\in [1,k]$ 的 $pre_i$ 都会清零。前面的答案多算了 $(\sum_{i=1}^{k}[pre_i>0])-1$ 次。

利用堆动态维护前 $k$ 个数，复杂度 $O(n\log n)$。

### Solution
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
int n,k;
int pre[N];
int a[N],tr[N];
inline int lowbit(int x){return x&-x;}
inline void update(int x,int k){
	while(x<=n)tr[x]+=k,x+=lowbit(x);
}
inline int query(int x,int s=0){
	while(x)s+=tr[x],x-=lowbit(x);
	return s;
}
priority_queue<pair<int,int>>q;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++)
		pre[i]=i-1-query(a[i]),update(a[i],1);//求逆序对
	int ans=0,pos=k;
	for(int i=1;i<=k;i++){
		if(pre[i])ans++;
		q.push({a[i],i});//第一个k-lentgth前缀
	}
	ans=-max(0ll,ans-1);
	for(int i=2;i<=n;i++){
		int flag=0;
		for(int j=pos+1;j<=pos+k-1&&j<=n;j++)
			if(q.top().first>a[j]){//动态维护
				q.pop(),q.push({a[j],j});
				if(pre[j]>(i-1)*(k-1))flag++;//计数
			}
		ans-=max(0ll,flag-1),pos+=k-1;
	}
	for(int i=1;i<=n;i++)ans+=ceil(pre[i]*1.0/(k-1));
	cout<<ans<<"\n";//AT 怎么还判行末换行呢
}
/*
"特別なことはないけど、君がいると十分です",
"今でもあなたは私の光",
"君ってさ、知らないうちに私の毎日になってたよ",
"君と話すと、なんか毎日がちょっと楽しくなるんだ",
"今日はなんでもない日。でも、ちょっとだけいい日",
*/
```

---

