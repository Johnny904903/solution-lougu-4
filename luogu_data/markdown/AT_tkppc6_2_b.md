# AT_tkppc6_2_b Replace to the Other

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tkppc6_2_b

## 题目描述

给定两个仅由 `A` 和 `B` 组成、长度为 $N$ 的字符串 $S$ 和 $T$。请判断是否可以通过以下操作将 $S$ 变为 $T$，如果可以，请求出所需操作次数的最小值。

- 可以选择一个整数 $i\ (1 \leq i < N)$，使得 $S_i = S_{i+1}$，然后将 $S_i$ 和 $S_{i+1}$ 分别替换为 `A`、`B` 中与当前字符不同的字符。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $S$ $T$

## 输出格式

如果可以通过题目中的操作将 $S$ 变为 $T$，请输出所需操作次数的最小值；如果无法变换，则输出 `-1`。

## 样例

### 样例输入 #1

```text
3
AAB
BAA
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3
ABA
AAA
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4
ABAB
ABAB
```

### 样例输出 #3

```text
0
```

## 提示

## 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $S$、$T$ 均为仅由 `A` 和 `B` 组成的长度为 $N$ 的字符串。

## 样例解释 1

例如，按照如下步骤操作是最优的：
- 以 $i=1$ 进行操作，此时 $S$ 变为 `BBB`。
- 以 $i=2$ 进行操作，此时 $S$ 变为 `BAA`，这与 $T$ 相同。

## 样例解释 2

由于无法进行任何一次操作，也就无法将 $S$ 变为 $T$，因此输出 `-1`。

## 样例解释 3

$S$ 和 $T$ 已经相同，因此无需进行任何操作。

原案：[NatsubiSogan](https://atcoder.jp/users/NatsubiSogan)

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AT_tkppc6_2_b Replace to the Other　题解

- 作者：Jorisy（UID 400269）
- 发布时间：2023-04-16 07:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/gxhq6u9y

考虑对问题进行转化。

将 $S,T$ 奇数位上的字母反转，则将问题转换为：一次操作可以交换 $S_i$ 与 $S_i+1$，问最少经过几次操作可以将 $S$ 变为 $T$。

令 $S,T$ 中 $\tt A$ 的个数分别为 $s_A,t_A$，则当 $s_A\neq t_A$ 时无解。

然后可以想到，对于 $S$ 中的第 $i$ 个 $\tt A$，我们最优必定是考虑移到 $T$ 中的第 $i$ 个 $\tt A$。而其中所花的代价就是其下标差的绝对值。

AC Code：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

vector<int>v;
int n,k,ans;

signed main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		char c;
		cin>>c;
		int p=c==('A'+(i&1));//反转奇数位
		if(p) v.push_back(i);
	}
	for(int i=1;i<=n;i++)
	{
		char c;
		cin>>c;
		int p=c==('A'+(i&1));
		if(p)
		{
			if(k>=v.size())//A 个数不同
			{
				puts("-1");
				return 0;
			}
			ans+=abs(v[k++]-i);//计算答案
		}
	}
	cout<<(v.size()==k?ans:-1)<<endl;
 	return 0;
}
```

---

### 题解 2：Replace to the Other 题解

- 作者：silvecor（UID 751017）
- 发布时间：2023-04-02 20:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cnb28coj

[题面(洛谷)](https://www.luogu.com.cn/problem/AT_tkppc6_2_b)

[题面(AtCoder)](https://atcoder.jp/contests/tkppc6-2/tasks/tkppc6_2_b)

AtCoder Problems 评级难度：$\texttt{\color{#bfbfbf}None}$。

## 思路

对于 $S$ 和 $T$，先将偶数位上的字符反转，于是操作就变成了：

- 对于 $S_i\not =S_{i+1}\ (1\le i< N)$，反转 $S_i$ 与 $S_{i+1}$。

不难想到的是，操作后 $S$ 和 $T$ 串中 `A` 的数量应分别和之前一致。所以如果 $S$ 和 $T$ 串中 `A` 的数量不一样，直接 `-1`。

否则，如果 `A` 的数量一样（令其为 $X$），令 $S$ 当中 `A` 的位置是 $P_1,\ P_2,\ P_3,\ \dots,\ P_X$，$T$ 当中 `A` 的位置是 $Q_1,\ Q_2,\ Q_3,\ \dots,\ Q_X$。

要使 $P$ 中元素都与 $Q$ 相等，不难想到对于每个 $i (1\le i\le X)$，要执行的操作数是 $|P_i-Q_i|$（可以理解成数轴上两点之间的距离）。举例如下：

$$S=\texttt{ABBB},\ T=\texttt{BBAB}\ (0)$$

$$S=\texttt{ABBB},\ T=\texttt{B{\color{red}AB}B}\ (1)$$

$$S=\texttt{ABBB},\ T=\texttt{{\color{red}{AB}}BB}\ (2)$$

那么答案就是 $\sum_{i=1}^X |P_i-Q_i|$ 了。

时间复杂度大约是 $O(N)$。

## 代码

``` cpp
#include <bits/stdc++.h>
// #include <atcoder/all>
using namespace std;
#define int long long
int n,ans;
string s,t;
vector<int> p,q;
inline void solve()
{
    cin>>n>>s>>t;
    for(int i=0;i<s.length();i++)
    {
        if(i&1)
        {
            s[i]='A'+(s[i]=='A');
            t[i]='A'+(t[i]=='A');
        }
        if(s[i]=='A')p.push_back(i);
        if(t[i]=='A')q.push_back(i);
    }
    if(p.size()!=q.size())
    {
        cout<<-1<<endl;
    }
    else
    {
        for(int i=0;i<p.size();i++)
        {
            ans+=abs(p[i]-q[i]);
        }
        cout<<ans<<endl;
    }
}
#undef int
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    solve();
    return 0;
}
```

---

### 题解 3：题解AT_tkppc6_2_b

- 作者：Forgotten_Dreams（UID 980236）
- 发布时间：2024-12-13 16:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u7e3y26u

**注：下面字符串下标从 $0$ 开始。**  
思路：因为字符串中只有 ```A``` 和 ```B``` 两个字母，再看到 $N \le 2 \times 10^5$，所以选择遍历。我们先把 $S$ 跟 $T$ 中的奇数下标的字符都变一遍（因为交换相邻的，也就是只有奇数下标才能发生变换），也就是把字符串中偶数位的 ```A``` 换成 ```B``` ，把 ```B``` 换成 ```A```，然后记录 $S$ 和 $T$ 中 ```A``` 出现的下标，存储到动态数组 $a$ 和 $b$ 里面。如果两个字符串中 $A$ 的数量不一样，就无法变换，直接输出 ```-1```。如果一样，就把 $a$ 和 $b$ 中相同下标的数相减，把所有得到的差加起来就行了（也就是把所有 $S$ 和 $T$ 中相邻的 ```A``` 的距离加起来）。    
**注意，数据过大，要开 ```long long```！**  

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
signed main(){
	int n;
	cin>>n;
	string s,t;
	cin>>s>>t;
	for(int i=0;i<n;i++){//变换 
        if(i%2==1){
            if(s[i]=='A')s[i]='B';
            else s[i]='A';
            if(t[i]=='A')t[i]='B';
            else t[i]='A';
        }
    }
	vector<int> sa,ta;
	for(int i=0;i<n;i++){//统计 
		if(s[i]=='A')sa.push_back(i);
		if(t[i]=='A')ta.push_back(i);
	}
	if(sa.size()!=ta.size()){//A的数量不同 
		cout<<-1<<endl;
		return 0;
	}
	int ans=0;
	for(int i=0;i<sa.size();i++)
	{
		ans+=abs(sa[i]-ta[i]);//距离 
	}
	cout<<ans<<endl;
	return 0;
}

```

---

### 题解 4：AT_tkppc6_2_b Replace to the Other 题解

- 作者：Akaurora（UID 840427）
- 发布时间：2023-11-11 10:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/50r9wk3g

#### 有人对这题研究一个小时为什么会 WA，结果发现自己是个给数组赋值时多打了一个等号导致一直没有 AC 的小丑，我不说是谁。

### 题目大意
有两个序列 $S$ 和 $T$，该序列只由 A 和 B 组成，若  $S_{i}=S_{i+1}$，则可以反转 $S_{i}$ 和 $S_{i+1}$，求使得 $S=T$ 的转换次数。


------------
### 思路
由于 $S_{i}=S_{i+1}$ 时才能反转，因此我们不妨改一下条件，让偶数位的 $S_{i}$ 和 $T_{i}$ 都反转，这样题目就变成了：
#### 交换 $S_{i}$ 和 $S_{i+1}$，使得 $S=T$
由于是交换得到的目标序列，因此如果能成功得到目标序列， $S$ 和 $T$ 中 A，B 的数量应该相等，否则无法得到目标序列。

接着考虑交换次数，我们以 A 为例，设置数组 a 和 b，交换后我们依次记录 A 在 $S$ 和 $T$ 的位置，即 A 在 $S$ 的位置分别为 $a_{1}, a_{2} \cdots a_{c}$（ c 为 $S$ 序列中 A 的数量），在 $T$ 的位置分别为 $b_{1}, b_{2} \cdots b_{d}$（d 为 $T$ 序列中 A 的数量）。

由于交换一次只能移动一个位置，那么 $S$ 中第 $i$ 个 A 移到 $T$ 最近的 A 所需要的次数就是 $|a_{i}-b_{i}|$。

以此类推，最终需要转换的次数就为

$$ans=\sum_{i=0}^{c} |a_{i}-b_{i}|$$


AT 那边的输出要换行，不要忘了。

#### 个人代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
string s,t;
ll n,c=0,d=0,ans=0;
ll a[500000],b[500000];
int main()
{
	cin>>n;
	cin>>s>>t;
	for(int i=1;i<n;i+=2){
		if(s[i]=='A') s[i]='B';
		else if(s[i]=='B') s[i]='A';
		if(t[i]=='A') t[i]='B';
		else if(t[i]=='B') t[i]='A';
	}//对偶数数位的序列进行转换处理 
	for(int i=0;i<n;i++){
		if(s[i]=='A') a[c]=i,c++;
		if(t[i]=='A') b[d]=i,d++; 
	}//记录A出现的次数以及位置 
	if(c!=d){
		cout<<-1<<endl;
		return 0;
	}//若不相等则无法转换到目标序列，输出-1 
	else for(int i=0;i<=c;i++){
		ans+=abs(a[i]-b[i]);
	}//计算总次数 
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 5：题解：AT_tkppc6_2_b Replace to the Other

- 作者：Kratos_Charger（UID 841550）
- 发布时间：2024-11-10 13:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/skgpt6ez

## AT_tkppc6_2_b Replace to the Other 题解

### Main-idea 

给定两个长度为 $n$ 的字符串 $s$ 和 $t$，可以进行若干次操作。每次操作选择一个偶数索引（从 $0$ 开始）的位置 $i$，如果 $s_i$ 和 $t_i$ 不同，可以将 $s_i$ 和 $t_{i+1}$ 同时翻转，即将 $s_i$ 和 $s_{i+1}$ 的值互换。现在，需要判断是否可以通过这种操作将字符串 $s$ 转换为字符串 $t$，并且输出最少的操作次数。如果无法转换，输出 `-1`。

### Solution

首先要理解翻转操作的限制和影响。每次操作只能选择偶数索引位置的字符，并翻转当前字符和下一个字符。这意味着不能随意改变任意位置的字符，只能局部地调整字符串。

需要分别记录 $s$ 和 $t$ 中字符 `A` 的位置，存储到动态数组 $a$ 和 $b$ 中。

如果 $s$ 和 $t$ 中 `A` 的数量不同，则无法通过任何操作使 $s$ 转换为 $t$，直接输出 $-1$。

否则，计算 $a$ 和 $b$ 中相同位置的字符 `A` 对应的距离，累加得到最少的操作次数。

### Code


```cpp
#include <bits/stdc++.h>
using namespace std;
long long ans=0;
int n;
string s,t;
vector<int> a,b;
int main(){
    cin>>n>>s>>t;
    for(int i=0;i<n;i++){
        if(i%2==1){
            if(s[i]=='A')s[i]='B';
            else s[i]='A';
            if(t[i]=='A')t[i]='B';
            else t[i]='A';
        }
    }
    for(int i=0;i<n;i++){
        if(s[i]=='A')a.push_back(i);
        if(t[i]=='A')b.push_back(i);
    }
    if(a.size()!=b.size()){
        cout<<"-1\n";
        return 0;
    }
    for(int i=0;i<b.size();i++){
        ans+=abs(a[i]-b[i]);
    }
    cout<<ans<<endl;
    return 0;
}

```

---

