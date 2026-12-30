# AT_abc025_c [ABC025C] 双子と○×ゲーム

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc025_c

## 题目描述

直大君和直子是双胞胎兄妹。他们有时会在假期一起玩游戏。

这个游戏基于井字棋，规则如下：

- 游戏使用一个 $3$ 行 $3$ 列的棋盘。游戏开始时，所有格子都是空的。
- 互相问候后，由直大君先手，轮流在棋盘上写下自己的符号。只能在尚未写过字的格子上写字。如果有多个空格，可以任选一个。直大君写“○”，直子写“×”。
- 共写 $9$ 次后，棋盘被填满。然后进行得分计算，得分高者获胜。

得分方法如下。设棋盘左上角为格子 $(1,1)$，从左上角向下走 $i-1$ 格、向右走 $j-1$ 格的位置为格子 $(i,j)$。

- 对于所有满足 $1 \leq i \leq 2$ 且 $1 \leq j \leq 3$ 的整数对 $(i,j)$，比较格子 $(i,j)$ 和 $(i+1,j)$ 上的符号。如果相同，则直大君获得 $b_{i,j}$ 分；如果不同，则直子获得 $b_{i,j}$ 分。
- 对于所有满足 $1 \leq i \leq 3$ 且 $1 \leq j \leq 2$ 的整数对 $(i,j)$，比较格子 $(i,j)$ 和 $(i,j+1)$ 上的符号。如果相同，则直大君获得 $c_{i,j}$ 分；如果不同，则直子获得 $c_{i,j}$ 分。

直大君和直子都会以使自己最终得分尽可能高的方式进行游戏。请计算双方在都采取最优策略时各自的得分。

## 输入格式

输入通过标准输入给出，格式如下：

> $b_{1,1}$ $b_{1,2}$ $b_{1,3}$  
> $b_{2,1}$ $b_{2,2}$ $b_{2,3}$  
> $c_{1,1}$ $c_{1,2}$  
> $c_{2,1}$ $c_{2,2}$  
> $c_{3,1}$ $c_{3,2}$

- 第 $1$ 行：三个整数 $b_{1,1}$（$0 \leq b_{1,1} \leq 100$）、$b_{1,2}$（$0 \leq b_{1,2} \leq 100$）、$b_{1,3}$（$0 \leq b_{1,3} \leq 100$），用空格分隔。
- 第 $2$ 行：三个整数 $b_{2,1}$（$0 \leq b_{2,1} \leq 100$）、$b_{2,2}$（$0 \leq b_{2,2} \leq 100$）、$b_{2,3}$（$0 \leq b_{2,3} \leq 100$），用空格分隔。
- 第 $3$ 行：两个整数 $c_{1,1}$（$0 \leq c_{1,1} \leq 100$）、$c_{1,2}$（$0 \leq c_{1,2} \leq 100$），用空格分隔。
- 第 $4$ 行：两个整数 $c_{2,1}$（$0 \leq c_{2,1} \leq 100$）、$c_{2,2}$（$0 \leq c_{2,2} \leq 100$），用空格分隔。
- 第 $5$ 行：两个整数 $c_{3,1}$（$0 \leq c_{3,1} \leq 100$）、$c_{3,2}$（$0 \leq c_{3,2} \leq 100$），用空格分隔。

## 输出格式

输出共 $2$ 行。第 $1$ 行输出直大君的得分，第 $2$ 行输出直子的得分。输出末尾需换行。

## 样例

### 样例输入 #1

```text
0 15 0
0 0 25
20 10
0 0
25 0
```

### 样例输出 #1

```text
15
80
```

### 样例输入 #2

```text
18 22 15
11 16 17
4 25
22 15
10 4
```

### 样例输出 #2

```text
72
107
```

## 提示

### 样例解释 1

- 例如，按照 $(2,1) \to (1,1) \to (2,2) \to (1,3) \to (1,2) \to (2,3) \to (3,1) \to (3,2) \to (3,3)$ 的顺序填写符号，最终棋盘如下：  
  ×○×  
  ○○×  
  ○×○  
- 此时，直大君的得分为 $b_{1,2} + b_{1,3} + b_{2,1} + c_{1,2} = 15 + 0 + 0 + 0 = 15$ 分。
- 直子的得分为 $b_{1,1} + b_{2,2} + b_{2,3} + c_{1,1} + c_{1,2} + c_{2,2} + c_{3,1} + c_{3,2} = 0 + 0 + 25 + 20 + 10 + 0 + 25 + 0 = 80$ 分。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_abc025_c [ABC025C] 双子と○×ゲーム

- 作者：残阳如血（UID 726139）
- 发布时间：2025-02-07 14:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/spny1amb

### $\textbf{Solution}$

~~开始想成博弈论了（~~

$3\times3$ 的棋盘，考虑直接暴力。

`dfs` 的参数应该传什么呢？
- 棋盘可以开一个全局变量，节省空间；
- 我们需要知道当前应该是谁操作，故记录当前操作次数。

`dfs` 的返回值应该是什么呢？

考虑在当前操作中（假设现在是先手操作），那么我们希望最大化自己的得分。

遍历每一种可以填的情况，在每一个情况中取一个最大值。

那么容易发现，`dfs` 的返回值应当为当前操作者的最优得分。

令先手最终得分为 $x$，后手最终得分为 $y$，考虑一个性质：
> $$
> x+y=\left(\sum\limits_{i=1}^{2}\sum\limits_{j=1}^{3}b_{i,j}\right)+\left(\sum\limits_{i=1}^{3}\sum\limits_{j=1}^{2}c_{i,j}\right)
> $$

可以发现最后统计分数的时候，$b_{i,j}$ 或是 $c_{i,j}$ 总会加入一个人的分数中，故总和保持不变。

那么我们只需要确定一个人的分数，就可以 $O(1)$ 推出另外一个人的分数。

这样就好啦！详见代码。

### $\textbf{Code}$

[record](https://atcoder.jp/contests/abc025/submissions/62464268)

```cpp
#include <bits/stdc++.h>
const int N = 5;

char board[N][N];
int sum, b[N][N], c[N][N];

int dfs(int step) { // 返回先手得分
	if (step == 9) { // 填满了
		int res = 0;
		for (int i = 0; i < 2; ++i)
			for (int j = 0; j < 3; ++j)
				if (board[i][j] == board[i + 1][j]) res += b[i][j];
		for (int i = 0; i < 3; ++i)
			for (int j = 0; j < 2; ++j)
				if (board[i][j] == board[i][j + 1]) res += c[i][j];
		return res;
	}
	if (step & 1) { // 后手，最小化得分
		int res = 2e9;
		for (int i = 0; i < 3; ++i)
			for (int j = 0; j < 3; ++j) {
				if (!board[i][j]) {
					board[i][j] = 'o';
					res = std::min(res, dfs(step + 1));
					board[i][j] = 0;
				}
			}
		return res;
	} else { // 先手，最大化得分
		int res = 0;
		for (int i = 0; i < 3; ++i)
			for (int j = 0; j < 3; ++j) {
				if (!board[i][j]) {
					board[i][j] = 'x';
					res = std::max(res, dfs(step + 1));
					board[i][j] = 0;
				}
			}
		return res;
	}
}

int main() {
	for (int i = 0; i < 2; ++i)
		for (int j = 0; j < 3; ++j) std::cin >> b[i][j], sum += b[i][j];
	for (int i = 0; i < 3; ++i)
		for (int j = 0; j < 2; ++j) std::cin >> c[i][j], sum += c[i][j];
	
	// 先用 sum 求出两个人的分数之和
	
	int t = dfs(0);
	std::cout << t << std::endl << sum - t << std::endl;
	return 0;
}
```

---

### 题解 2：题解：AT_abc025_c [ABC025C] 双子と○×ゲーム

- 作者：dessell（UID 834967）
- 发布时间：2025-12-22 19:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/71d6pxus

## [题目传送门](https://www.luogu.com.cn/problem/AT_abc025_c)

## 思路
~~看到最优策略就想成博弈论了，尝试推了半天没有推出来，结果发现数据范围超小。~~

看数据范围，$3\times3$ 的棋盘，考虑暴力搜索。那就定义一个`dfs`状态吧。我们需要知道当前应该是谁操作，故记录当前操作次数。`dfs(i)` 表示当前走到第 $i$ 步时先手的最大分数。

模拟一下状态：
- 假设现在是先手操作，我们希望最大化自己的得分，遍历每一种可以填的情况，在每一个情况中取一个最大值。
- 同样的，如果现在是后手操作，我们希望最小化对方的得分，遍历每一种可以填的情况，在每一个情况中取一个最小值。

求出了先手的分数，那后手的呢？

发现最后统计分数的时候，$b_{i,j}$ 或是 $c_{i,j}$ 总会加入一个人的分数中，故总和保持不变。

那么我们算出 $b$ 和 $c$ 数组的总和，这样我们只需要确定一个人的分数，就可以 $O(1)$ 推出另外一个人的分数。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int a[5][5],b[5][5],c[5][5],sum,ans;
int dfs(int cnt){
	if(cnt>9){//取完了 
		int res=0;
		for(int i=1;i<=2;i++){
			for(int j=1;j<=3;j++){
				if(a[i][j]==a[i+1][j]) res+=b[i][j];
			}
		}
		for(int i=1;i<=3;i++){
			for(int j=1;j<=2;j++){
				if(a[i][j]==a[i][j+1]) res+=c[i][j];
			}
		}
		return res;
	}
	else if(cnt%2){//先手 
		int res=0;
		for(int i=1;i<=3;i++){
			for(int j=1;j<=3;j++){
				if(!a[i][j]){
					a[i][j]=1;
					res=max(res,dfs(cnt+1));
					a[i][j]=0;
				}
			}
		}
		return res;
	}
	else{//后手 
		int res=1e9;
		for(int i=1;i<=3;i++){
			for(int j=1;j<=3;j++){
				if(!a[i][j]){
					a[i][j]=2;
					res=min(res,dfs(cnt+1));
					a[i][j]=0;
				}
			}
		}
		return res;
	}
}
int main(){
	for(int i=1;i<=2;i++){
		for(int j=1;j<=3;j++){
			cin>>b[i][j];
			sum+=b[i][j];
		}
	}
	for(int i=1;i<=3;i++){
		for(int j=1;j<=2;j++){
			cin>>c[i][j];
			sum+=c[i][j];
		}
	}
	ans=dfs(1);
	cout<<ans<<"\n"<<sum-ans;
	return 0;
}
```

---

### 题解 3：我不知道啊？

- 作者：OIkawaRitsuko（UID 529262）
- 发布时间：2023-03-19 15:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ykhhb26y

# Solution
water~water

暴搜，枚举其中一方每一步走的方式，最后一方的结果是搜出来的答案，另一方的答案显然是 $\sum_{i=1}^{3}\sum_{j=1}^3(b_{i,j}+c_{i,j})$ 减去搜出来的答案的结果。

对于所有的 $9$ 步，每次都枚举剩余的所有情况，因此总复杂度 $\text{O}(9^9)$，同时注意输出最后要加一个换行符。
```cpp
int dfs(int now[4][4],int cnt)
{
    if(cnt==9)
    {
        int res=0;
        for(int i=1;i<=3;i++) for(int j=1;j<=3;j++) if(now[i][j]==now[i+1][j]) res+=b[i][j];
        for(int i=1;i<=3;i++) for(int j=1;j<=3;j++) if(now[i][j]==now[i][j+1]) res+=c[i][j];
        return res;
    }
    int s=INT_MAX;
    if(cnt%2==0)
    {
        s=-INT_MAX;
        for(int i=1;i<=3;i++) for(int j=1;j<=3;j++)
        {
            if(now[i][j]!=0) continue;
            now[i][j]=1;
            s=std::max(s,dfs(now,cnt+1));
            now[i][j]=0;
        }
    }
    else
    {
        for(int i=1;i<=3;i++) for(int j=1;j<=3;j++)
        {
            if(now[i][j]!=0) continue;
            now[i][j]=-1;
            s=std::min(s,dfs(now,cnt+1));
            now[i][j]=0;
        }
    }
    return s;
}
```

---

