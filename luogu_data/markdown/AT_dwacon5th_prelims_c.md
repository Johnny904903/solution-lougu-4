# AT_dwacon5th_prelims_c k-DMC

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2525 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_dwacon5th_prelims_c

## 题目描述

Dwango 的内容分发基础系统 Dwango Media Cluster，简称 DMC。  
觉得这个名字很酷的“ニワンゴくん”决定将字符串的 DMC 特征定义为一个数值。  
具体来说，给定一个长度为 $N$ 的字符串 $S$ 和一个不小于 3 的整数 $k$，我们将满足以下条件的整数三元组 $(a, b, c)$ 的个数称为 $S$ 的 $k$-DMC 数。

- $0 \leq a$
- $S[a]$ 为 `D`
- $S[b]$ 为 `M`
- $S[c]$ 为 `C`
- $c - a < k$

这里，$S[a]$ 表示 $S$ 的第 $a$ 个字符。字符串的第一个字符编号为 $0$（即 $0 \leq a \leq N-1$）。

对于给定的字符串 $S$ 和 $Q$ 个整数 $k_0, k_1, \ldots, k_{Q-1}$，请分别计算每个 $k_i$ 的 $k_i$-DMC 数。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $S$ $Q$ $k_0$ $k_1$ $\ldots$ $k_{Q-1}$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行（$0 \leq i \leq Q-1$）输出字符串 $S$ 的 $k_i$-DMC 数。

## 样例

### 样例输入 #1

```text
18
DWANGOMEDIACLUSTER
1
18
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
18
DDDDDDMMMMMCCCCCCC
1
18
```

### 样例输出 #2

```text
210
```

### 样例输入 #3

```text
54
DIALUPWIDEAREANETWORKGAMINGOPERATIONCORPORATIONLIMITED
3
20 30 40
```

### 样例输出 #3

```text
0
1
2
```

### 样例输入 #4

```text
30
DMCDMCDMCDMCDMCDMCDMCDMCDMCDMC
4
5 10 15 20
```

### 样例输出 #4

```text
10
52
110
140
```

## 提示

## 限制条件

- $3 \leq N \leq 10^6$
- $S$ 是由 `A` 到 `Z` 组成的字符串
- $1 \leq Q \leq 75$
- $3 \leq k_i \leq N$
- 输入的所有数值均为整数

## 样例解释 1

$(a, b, c) = (0, 6, 11)$ 满足条件。  
Dwango Media Cluster 按照“ニワンゴくん”的定义，似乎并不太像 DMC。

## 样例解释 2

有 $6 \times 5 \times 7$ 种组合可能。

## 样例解释 3

除了 $c-a$ 的条件外，$(a, b, c) = (0, 23, 36), (8, 23, 36)$ 满足条件。  
顺便一提，DWANGO 是 “Dial-up Wide Area Network Gaming Operation” 的首字母缩写。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT_dwacon5th_prelims_c k-DMC 题解

- 作者：harmis_yz（UID 993404）
- 发布时间：2023-11-22 18:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rjdyx23l

## 分析

先考虑 $k=n$ 的情况。

对于 $s_j=M$ 的时候，其能够匹配的 $s_i=D$ 的数量很显然是 $i \le j-1$ 的时候的数量，求前缀和就能得到。而对于 $s_j=C$ 的时候，能够完整匹配的就是 $i \le j-1$ 的时候所有 $s_i=M$ 能够匹配的数量之和，再套个前缀和就行了。复杂度是 $O(n)$ 的。

考虑 $3 \le k \le n$ 的情况。

和上面的差不多，对于 $s_j=C$ 的时候，它能够得到贡献的 $M,D$ 都是在 $[j-k+1,j]$ 的。处理这个，只需要在 $j-k$ 没有越界的时候减去 $s_{j-k}$ 的贡献。如果 $s_{j-k}=M$，因为 $s_{j-k}$ 之前所有的 $D$ 对 $j$ 的贡献都减完了，所以将 $M$ 出现数量的和 $-1$（这个后面会用到）。如果 $s_{j-k}=D$，其贡献是 $[j-k+1,j]$ 中 $M$ 的数量，这个已经统计出来了，直接剪掉即可。如果 $s_{j-k}=C$，则不理会，因为它本身不会产生贡献。至于 $s_j=M,D$ 的情况，跟 $k=n$ 的时候差不多，只需要注意 $M$ 的数量。

单次询问的答案就是所有 $s_j=C$ 的时候得到贡献之和。复杂度 $O(qn)$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define re register
#define il inline
#define PII pair<int,int>
#define x first
#define y second 

const int N=1e6+10;
int n,q,k;
string s;

il void solve(){
	cin>>n>>s>>q;
	while(q--){
		cin>>k;
		int ans=0,sum_d=0,sum_m=0,sum=0;
		for(re int i=0;i<n;++i){
			if(i-k>=0){
				if(s[i-k]=='D') sum-=sum_m,--sumd;
				if(s[i-k]=='M') --sum_m;
			}
			if(s[i]=='D') ++sum_d;
			if(s[i]=='M') sum+=sum_d,++sum_m;
			if(s[i]=='C') ans+=sum;
		}
		cout<<ans<<"\n";
	}
	return ;
}

signed main(){
	solve();
	return 0;
}

```

---

### 题解 2：AT4496

- 作者：yuheng_wang080904（UID 305424）
- 发布时间：2022-04-03 12:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9pjxr4gr

## 题目分析

~~这道题好像没人做嘛！~~

这道题一开始读时很难想到办法，$N$ 的范围是 $1000000$，$Q$ 的范围是 $75$，乘起来是 $75000000$，因此算法只能是 $O(n)$。

对于每次查询，字符串是必须要遍历一遍的，这一遍遍历，是必须要完成 $(D,M,C)$ 的配对的。

$k$ 的限制导致我们循环遍历时，像滑动窗口一样，会有 $D$ 离开这个窗口，而因此导致数量减少。

既然这样，那么这次遍历，我们可以找到所有的 $D$，由于 $k$ 的限制，而要找到 $M$，只能再次遍历，为了省掉这次遍历，我们很快就能想到使用前缀和！

至此，对于每个循环 $i$ 值时的 $(D,M)$ 配对的个数就可以知道了， 每次 $i$ 加一时要注意离开窗口的 $D$ 的判断！这时就要用到预处理的前缀和。

然后每当窗口内进入 $C$ 时，$ans$ 就要增加窗口内的 $(D,M)$ 配对个数。

这样，这道难题就能被我们成功解决了！

## 代码

接下来贴代码，希望大家能掌握思路，不要抄袭！

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,q,k[100];
int m[1000005];//m数组做前缀和用
string s;
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>s>>q;
    for(int i=0;i<q;i++)cin>>k[i];
    for(int i=1;i<=n;i++)m[i]=m[i-1]+(s[i-1]=='M');//预处理做'M'数量的前缀和
    for(int i=0;i<q;i++){
	long long sumD=0,sumpair=0,ans=0;
        //sumD是D的数量
        //sumpair是窗口内满足条件的(D,M)的组数
	for(int j=0;j<n;j++){
	    if(j-k[i]>=0&&s[j-k[i]]=='D'){//这里注意要判断离开窗口的D
		sumD--;//离开一个D，于是sumD的值减去1
		sumpair-=(m[j]-m[j-k[i]]);//同时sumpair的值也要减去由离开的D产生的(D,M)组合
	    }
	    if(s[j]=='D')sumD++;//出现D时，sumD加1
	    if(s[j]=='M')sumpair+=sumD;//出现M时，(D,M)组合要增加sumD的值，因为这个M可以和窗口内的所有D产生组合
 	    if(s[j]=='C')ans+=sumpair;//出现C时，结果ans要增加sumpair的值，因为这个C可以和窗口内的所有(D,M)产生组合
	}
	cout<<ans<<"\n";
    }
    return 0;
}

```

---

